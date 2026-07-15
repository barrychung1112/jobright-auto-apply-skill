# Application Policy

Use this when entering material answers, credentials, documents, or submitting.

## Answer confidence

| Class | Use |
|---|---|
| Trusted | Exact value from Jobright Autofill, approved profile, current user answer, exact-origin credential, or saved user rule. Fill. |
| Derived | Formatting of Trusted facts, such as phone country code or distance inferred from a trusted current city/address. Fill and verify. |
| Unknown | Missing, ambiguous, stale, conflicting, or employer-specific without a rule. Ask once. |

Submit only when every required material answer is Trusted or Derived.

## Never guess

Do not guess legal name, citizenship, residency, work authorization, sponsorship, salary, availability, current residence, criminal/conflict history, prior employment, experience, licenses, education, disability, demographics, or certifications.

Reusable defaults must come from `references/user-preferences.md` resolution or the current user's approved answers. Do not use another user's sponsorship, salary, GPA, location, demographic, or work-authorization defaults.

Safe generic defaults:

- Source: prefer `Jobright`, `online job board`, or `Other`.
- Technical assessment language: use the user's configured preference; if missing and Python is offered, ask once before saving it as a preference.
- Distance/relocation/hybrid/commute willingness: use the user's configured preference; if missing, ask once.
- Current employer: use `N/A` only when Trusted profile data or a current user answer confirms the user is not employed.

For “currently live within X distance/geography” questions, infer from trusted current city/address first. Answer only when the address and boundary are clear; otherwise ask.

For voluntary demographic questions, never invent. Use saved profile data if already present; otherwise choose “Decline / Prefer not to answer” when available.

## Documents

Generated resumes/cover letters must match the current company and role and contain only supported facts. Stop for invented skills, employers, dates, metrics, titles, education, or authorization claims.

## Credentials and secrets

- Use saved credentials only for the exact employer origin.
- For new accounts, generate a unique browser-generated or random password.
- Store passwords only in the browser password manager or a destination explicitly authorized by the user.
- After secret entry, do not snapshot, screenshot, trace, dump page text, echo commands, or report the secret.
- Handle a matching email verification code through `gmail-confirmation.md` when a connected mailbox is available.
- Pause for CAPTCHA, non-email MFA, security questions, recovery, unavailable verification mail, or unclear password-storage prompts.

## Submission gate

Verify company, role, documents, required fields, material answers, and consent text. Submit once. Require confirmation evidence before marking applied; if confirmation is ambiguous, do not retry automatically.
