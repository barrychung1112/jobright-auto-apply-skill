# SAP SuccessFactors

Load this reference only for SuccessFactors employer origins or pages.

## Page and control handling

- Preserve the original job URL and requisition identifier before entering the application flow.
- Treat the site as stateful: refresh references after navigation or a modal, and use targeted snapshot extraction.
- For custom comboboxes, open the control and select from the currently visible `[role=option]` list. Scope to visible options when hidden native options create duplicate matches.
- Use native `selectOption`, `check`, and `uncheck` for real `<select>`, radio, and checkbox controls. If a native control is visually wrapped and a normal action hangs, verify its DOM state before using a force action.
- Batch deterministic same-page fields and return only compact non-secret verification values.

## Account and secret sequence

1. Complete non-secret fields, profile visibility, and privacy consent first.
2. Take the final safe snapshot and capture account-submit references.
3. Generate and store the unique password under the credential policy.
4. Fill password and confirmation with output redirected. Verify only length or match state.
5. Delete the temporary secret immediately, submit the account, and do not snapshot unless navigation has removed the secret fields.

## Session-expiry evidence

Treat these as evidence of an expired or invalid application session:

- a URL containing `loginFlowRequired=true`;
- the privacy DWR request returning `302` to `blank.html`;
- stale CSRF or AJAX tokens;
- browser Back failing with `ERR_CACHE_MISS`.

Do not keep using the expired form or assume its values reached the server.

## Recovery

1. Inspect URL, recent requests, and account state to confirm expiry.
2. Create the account or sign in through a fresh flow. Accept privacy terms before entering the secret when possible.
3. Reopen the original job URL or requisition identifier from the authenticated session.
4. Refill and re-verify the application from trusted answers and current documents.
5. Submit once and require confirmation. Never retry an application that may already have succeeded.

## Timed-out actions

When a click or check timed out, inspect URL, dialog presence, field state, status text, and recent requests before retrying. SuccessFactors may apply the action while the automation waits for an event that never arrives.

Examples:

- An `Accept` click timed out but the dialog disappeared and the page showed `Data privacy statement has been accepted`.
- A forced native checkbox action timed out while `isChecked()` became true.

Treat verified state as success; do not repeat the action merely because the command timed out.
