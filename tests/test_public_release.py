import json
import re
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
SKILL_ROOT = REPO_ROOT / "skills" / "jobright-auto-apply"
TEXT_SUFFIXES = {".md", ".json", ".py", ".yaml", ".yml"}


def release_texts():
    for path in REPO_ROOT.rglob("*"):
        if ".git" in path.parts:
            continue
        if path.is_file() and path.suffix.casefold() in TEXT_SUFFIXES:
            yield path, path.read_text(encoding="utf-8")


class PublicReleaseTests(unittest.TestCase):
    def test_contains_no_machine_specific_user_path(self):
        for path, text in release_texts():
            self.assertNotRegex(text, r"(?i)[a-z]:\\users\\[^\\\s]+", path)

    def test_contains_no_literal_email_address(self):
        email = re.compile(r"(?i)\b[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}\b")
        for path, text in release_texts():
            self.assertIsNone(email.search(text), path)

    def test_contains_no_common_secret_literals(self):
        secret_patterns = [
            re.compile(r"gh[pousr]_[A-Za-z0-9]{20,}"),
            re.compile(r"AIza[0-9A-Za-z_-]{30,}"),
            re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
            re.compile(
                r"(?i)(password|api[_-]?key|client[_-]?secret|access[_-]?token)"
                r"\s*[:=]\s*['\"][^'\"]{8,}['\"]"
            ),
        ]
        for path, text in release_texts():
            for pattern in secret_patterns:
                self.assertIsNone(pattern.search(text), f"{path}: {pattern.pattern}")

    def test_repository_contains_no_private_runtime_artifacts(self):
        forbidden_suffixes = {".xlsx", ".xls", ".pdf", ".zip", ".har"}
        for path in REPO_ROOT.rglob("*"):
            if path.is_file():
                self.assertNotIn(path.suffix.casefold(), forbidden_suffixes, path)

    def test_preference_template_contains_no_personal_answers(self):
        path = SKILL_ROOT / "examples" / "jobright-user-preferences.example.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        personal_keys = {
            "work_authorized",
            "sponsorship_now",
            "sponsorship_future",
            "salary_expectation_usd",
            "gpa",
            "assessment_language_preference",
            "distance_relocation_commute_willing",
        }
        for key in personal_keys:
            self.assertIsNone(data[key], key)
        self.assertEqual(data["location_preferences"], [])

    def test_email_verification_has_automatic_polling_window(self):
        text = (SKILL_ROOT / "references" / "gmail-confirmation.md").read_text(
            encoding="utf-8"
        ).casefold()
        self.assertIn("10–15 seconds", text)
        self.assertIn("60 seconds", text)
        self.assertIn("verification code", text)

    def test_customization_example_contains_no_borrowed_default(self):
        path = (
            SKILL_ROOT
            / "examples"
            / "jobright-resume-customization-preferences.example.json"
        )
        data = json.loads(path.read_text(encoding="utf-8"))
        self.assertIsNone(data["default_action"])

    def test_utf8_has_no_replacement_characters(self):
        for path, text in release_texts():
            self.assertNotIn("\ufffd", text, path)


if __name__ == "__main__":
    unittest.main()
