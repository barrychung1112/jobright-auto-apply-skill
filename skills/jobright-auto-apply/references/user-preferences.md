# User Preferences

Use this when a personal answer default is needed or missing.

## Resolve preferences

Read preferences in order:

1. task-supplied answer;
2. `JOBRIGHT_USER_PREFERENCES`;
3. `.codex/jobright-user-preferences.json` under the current workspace root;
4. `$CODEX_HOME/jobright-user-preferences.json`.

If no file exists, ask before using any personal default and offer to copy `examples/jobright-user-preferences.example.json` to a private local location.

## Preference rules

- Treat configured values as Trusted only for equivalent wording and consequences.
- Never reuse another user's preferences.
- Never treat example values, repository history, or public documentation as user answers.
- If an answer is missing, ask once and offer to save it.
- Store preferences only about routine answers, not passwords, OTPs, tokens, full resume text, or protected secrets.

Common preference keys:

- `work_authorized`
- `sponsorship_now`
- `sponsorship_future`
- `salary_expectation_usd`
- `gpa`
- `assessment_language_preference`
- `location_preferences`
- `distance_relocation_commute_willing`
- `demographic_disclosure_policy`
