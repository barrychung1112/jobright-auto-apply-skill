# Jobright Auto Apply Skill

A portable Codex skill for processing an authorized Jobright AI Agent queue. It supports persistent browser sessions, local user preferences, Excel duplicate prevention, resume-customization rules, external employer forms, and read-only Gmail verification.

The repository contains no user profile, resume, workbook, credentials, browser session, application history, or preselected legal and employment answers. Those stay local to each user.

## Install

Ask Codex to install `skills/jobright-auto-apply` from this GitHub repository.

Or clone the repository and copy `skills/jobright-auto-apply` into your Codex skills directory:

```text
~/.codex/skills/jobright-auto-apply
```

Restart Codex after installation if the skill does not appear immediately.

## First-time setup

1. Copy the JSON files under `skills/jobright-auto-apply/examples` to a private workspace `.codex` directory.
2. Fill only your own approved preferences. Leave unknown personal answers as `null`.
3. Set `JOBRIGHT_TRACKER_PATH` or configure a private tracker path. Do not put the workbook in this repository.
4. Sign in to Jobright once with a persistent local browser profile. Never share or commit that profile.
5. Connect Gmail only if you want automatic read-only verification-code and submission-confirmation checks.

Example private layout:

```text
your-workspace/
  .codex/
    jobright-auto-apply.json
    jobright-user-preferences.json
    jobright-resume-customization-preferences.json
```

## Safety model

- Applies only to a queue or batch the user authorizes.
- Never borrows another user's salary, GPA, sponsorship, work authorization, location, or demographic answers.
- Blocks likely duplicate or uncertain applications with a local Excel tracker.
- Submits once and requires confirmation evidence before marking an application complete.
- Keeps passwords, verification codes, resumes, browser profiles, trackers, screenshots, and logs out of the repository.
- Pauses for material unknowns, CAPTCHA, non-email MFA, conflicting identity, wrong documents, and unresolved submission status.

## Validation

From the repository root:

```text
python -m unittest discover -s skills/jobright-auto-apply/scripts -p "test_*.py"
python skills/jobright-auto-apply/scripts/validate_guidance.py
python -m unittest discover -s tests -p "test_*.py"
```

## License

MIT
