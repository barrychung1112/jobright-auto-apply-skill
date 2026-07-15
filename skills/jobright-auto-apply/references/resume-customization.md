# Resume Customization Prompts

Load this reference before clicking any Jobright resume customization prompt.

## Preference file

Resolve the customization preference file in this order:

1. `.codex/jobright-resume-customization-preferences.json` under the current workspace root;
2. `JOBRIGHT_RESUME_CUSTOMIZATION_PREFERENCES`;
3. `$CODEX_HOME/jobright-resume-customization-preferences.json`.

If no file exists, copy the example to the workspace with an empty `rules` array before asking the user.

## Decision rule

- Do not assume another user's customization choice.
- Before choosing among customization options, compare the prompt text, company, role, and visible options against saved rules.
- If a saved rule matches, apply it automatically and continue.
- If no rule matches, pause and ask for the exact choice. Record the selected choice, normalized prompt signature, company/role scope when relevant, visible options, timestamp, and rationale before continuing.
- When a user configures `default_action`, apply it only to equivalent prompts. Ask again when the options or consequences differ materially.

## Safety

- Review any generated customized resume or cover letter against trusted facts before submission.
- Reject unsupported claims, wrong company/role files, invented metrics, wrong employers, wrong dates, or wrong authorization statements.
- Keep preference records about choices, not secrets. Never store passwords, OTPs, tokens, or private document contents in this file.
