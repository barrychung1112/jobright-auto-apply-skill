# Exception Playbook

Use only for embedded/external employer flows, account creation, timeouts, wrong uploads, interrupted sessions, or uncertain submits.

## Low-token debugging

- Refresh refs after navigation, modal changes, or stale-element errors only.
- Save full snapshots to temp files; extract targeted labels, values, refs, and errors.
- Batch deterministic fields. Keep secrets and Unknowns out of dumps.
- On timeout, inspect current URL/DOM/dialog/recent requests before retrying; the click may have worked.

## Queue exceptions

- Expired: `Remove & Continue`; record evidence.
- Closed/duplicate: skip only with reliable evidence.
- Existing completed or uncertain tracker row: do not reapply automatically.

## Embedded applications

1. Review generated documents for supported facts.
2. Let Jobright scan/autofill.
3. Inspect employer-required fields, not only Jobright counters.
4. Resolve Trusted/Derived fields, submit once, require confirmation.

If Jobright counter is stale but employer field visibly contains a valid value, trust the employer page after targeted verification.

## External employer sites

1. Verify same company/role after `Apply Now`.
2. Use exact-origin login or create account under credential policy.
3. Autofill/review each page; resolve only Trusted/Derived answers.
4. At review, compare material answers and attachments, submit once, require confirmation.
5. Mark Jobright applied only after confirmation.

If origin is SAP SuccessFactors, read `successfactors.md`.

## Stop conditions

Handle connected-mailbox verification through `gmail-confirmation.md`. Pause for CAPTCHA, non-email MFA, unavailable or unmatched verification mail after 60 seconds, recovery, security questions, wrong documents, wrong company/role, or unclear password storage.

## Uncertain submission

Confirmation evidence can be employer confirmation text, role-specific application id, strict matching confirmation email, or user's exact success report. A disabled button/spinner/click alone is insufficient.

If confirmation is missing:

1. Record URL/status without secrets.
2. Check inline errors and recent requests once.
3. If Gmail matches the application email, read `gmail-confirmation.md` and run one strict read-only search.
4. If still unresolved, record `待確認`, do not retry, and report duplicate-submission risk.
