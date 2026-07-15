import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from tracker_guard import (
    canonical_url,
    classify_match,
    normalize_text,
    resolve_tracker,
)


class IdentityTests(unittest.TestCase):
    def test_normalizes_unicode_case_spacing_and_punctuation(self):
        self.assertEqual(normalize_text("  ÁCME Labs, Inc.  "), "acme labs inc")

    def test_exact_company_and_requisition_is_hard_duplicate(self):
        candidate = {"company": "Example Labs", "employer_job_id": "50003", "role": "Analyst"}
        record = {"company": "Example Labs", "employer_job_id": "50003", "role": "Senior Analyst"}
        self.assertEqual(classify_match(candidate, record)["level"], "hard")

    def test_canonical_url_is_hard_duplicate(self):
        left = "https://example.com/jobs/42?utm_source=jobright&Codes=W-1"
        right = "https://example.com/jobs/42?Codes=W-1&utm_medium=email"
        self.assertEqual(canonical_url(left), canonical_url(right))
        self.assertEqual(classify_match({"job_url": left}, {"job_url": right})["level"], "hard")

    def test_same_company_and_role_without_ids_is_hard_duplicate(self):
        candidate = {"company": "Acme", "role": "Data Analyst"}
        record = {"company": "ACME", "role": "Data-Analyst"}
        self.assertEqual(classify_match(candidate, record)["level"], "hard")

    def test_same_company_and_role_with_conflicting_ids_is_possible(self):
        candidate = {"company": "Acme", "role": "Data Analyst", "employer_job_id": "A2"}
        record = {"company": "Acme", "role": "Data Analyst", "employer_job_id": "A1"}
        self.assertEqual(classify_match(candidate, record)["level"], "possible")

    def test_unknown_role_is_warning_not_duplicate(self):
        candidate = {"company": "Example Networks", "role": "Software Engineer"}
        record = {"company": "Example Networks", "role": "Unknown role"}
        self.assertEqual(classify_match(candidate, record)["level"], "warning")


class ResolverTests(unittest.TestCase):
    def test_explicit_path_wins(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            explicit = root / "chosen.xlsx"
            explicit.touch()
            other = root / "job_application_tracker.xlsx"
            other.touch()
            result = resolve_tracker(explicit=explicit, workspace_roots=[root], home=root)
            self.assertEqual(result["status"], "resolved")
            self.assertEqual(Path(result["path"]), explicit.resolve())

    def test_home_relative_config_resolves(self):
        with tempfile.TemporaryDirectory() as temp:
            home = Path(temp)
            workbook = home / "Documents" / "job_application_tracker.xlsx"
            workbook.parent.mkdir()
            workbook.touch()
            workspace = home / "workspace"
            config_dir = workspace / ".codex"
            config_dir.mkdir(parents=True)
            (config_dir / "jobright-auto-apply.json").write_text(
                json.dumps({"tracker": {"base": "home", "path": "Documents/job_application_tracker.xlsx"}}),
                encoding="utf-8",
            )
            result = resolve_tracker(workspace_roots=[workspace], home=home, environ={})
            self.assertEqual(result["status"], "resolved")
            self.assertEqual(Path(result["path"]), workbook.resolve())

    def test_multiple_discovered_files_are_ambiguous(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "a").mkdir()
            (root / "b").mkdir()
            (root / "a" / "job_application_tracker.xlsx").touch()
            (root / "b" / "job_application_tracker.xlsx").touch()
            result = resolve_tracker(workspace_roots=[root], home=root, environ={})
            self.assertEqual(result["status"], "ambiguous")
            self.assertEqual(len(result["candidates"]), 2)


if __name__ == "__main__":
    unittest.main()
