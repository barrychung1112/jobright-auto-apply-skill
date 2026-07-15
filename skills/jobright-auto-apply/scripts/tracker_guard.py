import argparse
import json
import os
import re
import unicodedata
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit


TRACKER_NAME = "job_application_tracker.xlsx"
CONFIG_NAME = "jobright-auto-apply.json"
UNKNOWN_ROLES = {
    "",
    "unknown",
    "role unknown",
    "unknown role",
    "unspecified",
    "not specified",
    "not provided",
}
DROP_QUERY_KEYS = {"ref", "referrer", "source", "trk", "trackingid"}
SYNC_ROOT_NAMES = (
    "OneDrive",
    "Documents",
    "Desktop",
    "Dropbox",
    "Google Drive",
    "iCloudDrive",
)


def normalize_text(value):
    text = unicodedata.normalize("NFKD", str(value or ""))
    text = "".join(char for char in text if not unicodedata.combining(char))
    text = unicodedata.normalize("NFKC", text).casefold()
    text = re.sub(r"[^\w]+", " ", text, flags=re.UNICODE)
    return " ".join(text.split())


def canonical_url(value):
    if not value:
        return ""
    parts = urlsplit(str(value).strip())
    if not parts.scheme or not parts.netloc:
        return normalize_text(value)
    query = []
    for key, item_value in parse_qsl(parts.query, keep_blank_values=True):
        lowered = key.casefold()
        if lowered.startswith("utm_") or lowered in DROP_QUERY_KEYS:
            continue
        query.append((key, item_value))
    query.sort(key=lambda item: (item[0].casefold(), item[1]))
    path = re.sub(r"/{2,}", "/", parts.path or "/")
    if path != "/":
        path = path.rstrip("/")
    return urlunsplit(
        (
            parts.scheme.casefold(),
            parts.netloc.casefold(),
            path,
            urlencode(query),
            "",
        )
    )


def classify_match(candidate, record):
    candidate_company = normalize_text(candidate.get("company"))
    record_company = normalize_text(record.get("company"))
    candidate_role = normalize_text(candidate.get("role"))
    record_role = normalize_text(record.get("role"))
    candidate_id = normalize_text(candidate.get("employer_job_id"))
    record_id = normalize_text(record.get("employer_job_id"))
    candidate_url = canonical_url(candidate.get("job_url"))
    record_url = canonical_url(record.get("job_url"))

    if candidate_company and candidate_company == record_company:
        if candidate_id and record_id and candidate_id == record_id:
            return {"level": "hard", "reason": "company+employer_job_id"}

    if candidate_url and record_url and candidate_url == record_url:
        return {"level": "hard", "reason": "canonical_job_url"}

    if candidate_company and candidate_company == record_company:
        if candidate_role in UNKNOWN_ROLES or record_role in UNKNOWN_ROLES:
            return {"level": "warning", "reason": "company_match_role_unknown"}
        if candidate_role and candidate_role == record_role:
            if candidate_id and record_id and candidate_id != record_id:
                return {"level": "possible", "reason": "same_role_conflicting_job_id"}
            if candidate_url and record_url and candidate_url != record_url:
                return {"level": "possible", "reason": "same_role_conflicting_job_url"}
            return {"level": "hard", "reason": "normalized_company+role"}

    return {"level": "none", "reason": "no_identity_match"}


def _safe_relative(base, relative_path):
    base = Path(base).expanduser().resolve()
    candidate = (base / relative_path).resolve()
    try:
        candidate.relative_to(base)
    except ValueError:
        return None
    return candidate


def _config_candidate(config_path, workspace, home):
    try:
        payload = json.loads(config_path.read_text(encoding="utf-8"))
        tracker = payload["tracker"]
        base_kind = tracker.get("base", "workspace")
        relative = tracker["path"]
    except (OSError, KeyError, TypeError, json.JSONDecodeError):
        return None

    if base_kind == "workspace":
        return _safe_relative(workspace, relative)
    if base_kind == "home":
        return _safe_relative(home, relative)
    if base_kind == "absolute":
        return Path(relative).expanduser().resolve()
    return None


def _resolved(path, source):
    return {"status": "resolved", "path": str(Path(path).resolve()), "source": source}


def resolve_tracker(explicit=None, workspace_roots=None, home=None, environ=None):
    roots = [Path(root).expanduser().resolve() for root in (workspace_roots or [])]
    home = Path(home or Path.home()).expanduser().resolve()
    environ = os.environ if environ is None else environ

    if explicit:
        path = Path(explicit).expanduser().resolve()
        if path.is_file():
            return _resolved(path, "explicit")
        return {"status": "missing", "reason": "explicit_path_not_found", "path": str(path)}

    env_path = environ.get("JOBRIGHT_TRACKER_PATH")
    if env_path:
        path = Path(env_path).expanduser().resolve()
        if path.is_file():
            return _resolved(path, "environment")

    for root in roots:
        config = root / ".codex" / CONFIG_NAME
        if config.is_file():
            candidate = _config_candidate(config, root, home)
            if candidate and candidate.is_file():
                return _resolved(candidate, "workspace_config")

    search_roots = list(roots)
    for name in SYNC_ROOT_NAMES:
        candidate = home / name
        if candidate.is_dir():
            search_roots.append(candidate.resolve())

    candidates = set()
    seen_roots = set()
    for root in search_roots:
        if root in seen_roots or not root.is_dir():
            continue
        seen_roots.add(root)
        try:
            for path in root.rglob(TRACKER_NAME):
                if path.is_file():
                    candidates.add(path.resolve())
        except (OSError, PermissionError):
            continue

    ordered = sorted(candidates, key=lambda path: str(path).casefold())
    if len(ordered) == 1:
        return _resolved(ordered[0], "bounded_discovery")
    if len(ordered) > 1:
        return {"status": "ambiguous", "candidates": [str(path) for path in ordered]}
    return {"status": "missing", "reason": "tracker_not_found"}


def main():
    parser = argparse.ArgumentParser(description="Resolve and classify Jobright tracker records")
    subparsers = parser.add_subparsers(dest="command", required=True)

    resolve_parser = subparsers.add_parser("resolve")
    resolve_parser.add_argument("--explicit")
    resolve_parser.add_argument("--workspace", action="append", default=[])
    resolve_parser.add_argument("--home")

    classify_parser = subparsers.add_parser("classify")
    classify_parser.add_argument("candidate", help="Candidate JSON object")
    classify_parser.add_argument("record", help="Existing record JSON object")

    args = parser.parse_args()
    if args.command == "resolve":
        result = resolve_tracker(
            explicit=args.explicit,
            workspace_roots=args.workspace,
            home=args.home,
        )
    else:
        result = classify_match(json.loads(args.candidate), json.loads(args.record))
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
