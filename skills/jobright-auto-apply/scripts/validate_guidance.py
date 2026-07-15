from pathlib import Path


SKILL_ROOT = Path(__file__).resolve().parents[1]

RULES = {
    "conditional reference loading": ("SKILL.md", ["Do not load every reference by default"]),
    "user preferences are external": ("SKILL.md", ["user-preferences.md", "local preferences"]),
    "browser choice": ("SKILL.md", ["browser driver", "Playwright"]),
    "submission once": ("SKILL.md", ["Submit once", "confirmation"]),
    "tracker transitions": ("references/excel-tracker.md", ["投遞中", "已申請", "待確認"]),
    "tracker no silent alternate": ("references/excel-tracker.md", ["Never create an untracked alternative"]),
    "answer confidence": ("references/application-policy.md", ["Trusted", "Derived", "Unknown"]),
    "no borrowed defaults": ("references/application-policy.md", ["Do not use another user's"]),
    "secret boundary": ("references/application-policy.md", ["After secret entry", "do not snapshot"]),
    "resume customization": ("references/resume-customization.md", ["Do not assume another user's"]),
    "gmail read only": ("references/gmail-confirmation.md", ["read-only", "mark messages read"]),
    "automatic email verification": ("references/gmail-confirmation.md", ["10–15 seconds", "60 seconds", "verification code automatically"]),
    "persistent browser profile": ("SKILL.md", ["persistent browser profile", "never publish"]),
    "successfactors": ("references/successfactors.md", ["loginflowrequired=true", "err_cache_miss"]),
}


def main() -> int:
    failures = []
    for rule_name, (relative_path, required_terms) in RULES.items():
        path = SKILL_ROOT / relative_path
        if not path.exists():
            failures.append(f"{rule_name}: missing {relative_path}")
            continue
        content = path.read_text(encoding="utf-8").casefold()
        missing = [term for term in required_terms if term.casefold() not in content]
        if missing:
            failures.append(f"{rule_name}: missing {', '.join(missing)}")

    if failures:
        for failure in failures:
            print(f"FAIL: {failure}")
        return 1
    print(f"PASS: {len(RULES)} guidance rules")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
