# Gmail Verification and Submission Confirmation

Load this reference for an email verification code or when browser submission confirmation is missing or ambiguous.

**REQUIRED SUB-SKILL:** Use `gmail:gmail` for connected mailbox search and reads.

## Mailbox boundary

- Verify that the connected Gmail address matches the email used for the application.
- Keep the workflow read-only. Do not mark messages read, label, archive, delete, forward, reply, or send.
- If Gmail is unavailable or connected to the wrong account, pause and preserve submission uncertainty without retrying.

## Verification codes

1. Record the time the code was requested, application company/role, and destination email when visible.
2. Wait 10–15 seconds, then search the connected matching mailbox for mail received after the request.
3. Match the sender or linked domain to the employer or ATS and require wording that identifies the same sign-in or application flow.
4. If no fresh code appears, refresh the narrow search at short intervals for up to 60 seconds total.
5. Fill a single fresh matching verification code automatically and continue. Never print, quote, log, or store the code.
6. After 60 seconds, or when identity/domain evidence conflicts, pause for user help. Do not request repeated codes automatically.

CAPTCHA, authenticator-app prompts, SMS codes, security keys, and recovery questions are not covered by mailbox automation; pause for the user.

## Narrow search

Record the attempt start time, company, exact role title, employer or ATS domain, and requisition identifier when available.

1. Search only mail received after the attempt start time.
2. Start with Gmail-native search using the company plus the requisition or distinctive role-title tokens.
3. Add employer or ATS sender domains when they are known.
4. For a batch, combine the initial search where practical, then classify each result against one job record.
5. If an expected submission confirmation is not found, refresh the narrow search until 60 seconds have elapsed from submission, then preserve uncertainty.

Use message summaries and snippets first. Read a full body only when a shortlisted message cannot be classified from its summary. Do not read an entire thread unless surrounding messages change the evidence.

## Strict success test

Count the email as submission confirmation only when it:

- arrived after the application attempt began;
- identifies the same company and the same role, or the same requisition identifier;
- comes from a sender or linked domain consistent with the employer or its ATS; and
- explicitly says `application received`, `application submitted`, or `thank you for applying`, or uses an unambiguous equivalent.

## Exclusions

Do not count:

- account creation or email verification when evaluating submission success;
- password reset or security notices;
- talent-community enrollment;
- job alerts or recommendations;
- incomplete-application reminders;
- generic recruiter outreach;
- marketing messages.

An interview invitation or recruiter reply is not automatically a submission receipt; accept it only if it also unambiguously identifies the submitted application for the same job.

## Result

Return compact evidence only:

- company and role;
- sender and subject;
- received time;
- matched requisition, when present;
- matched confirmation phrase.

Do not quote the full email body. If any identity or wording check conflicts, classify the message as ambiguous, do not resubmit, and pause.
