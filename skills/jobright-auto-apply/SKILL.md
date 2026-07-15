---
name: jobright-auto-apply
description: Use when processing an authorized Jobright AI Agent queue or browser-extension application, including embedded forms, external employer sites, resume customization, account creation, duplicate prevention, email verification, interrupted sessions, or uncertain submission status.
---

# Jobright Auto Apply

Apply only to the queue and batch the user authorized. Automate routine decisions from local user preferences; pause only for material unknowns, conflicts, or blockers.

## Load only what the current step needs

| Trigger | Read |
|---|---|
| First use or a personal answer is needed | [user-preferences.md](references/user-preferences.md) |
| Form answers, credentials, documents, or submission | [application-policy.md](references/application-policy.md) |
| First job, duplicate check, or tracker write | [excel-tracker.md](references/excel-tracker.md) |
| External site, account, timeout, interrupted flow, or uncertain submit | [exception-playbook.md](references/exception-playbook.md) |
| Jobright offers resume or cover-letter customization | [resume-customization.md](references/resume-customization.md) |
| SAP SuccessFactors origin | [successfactors.md](references/successfactors.md) |
| Verification email/code or ambiguous browser confirmation | [gmail-confirmation.md](references/gmail-confirmation.md) |

Do not load every reference by default.

## Core flow

1. Use the browser driver requested by the user, including Playwright. Otherwise use an available authenticated browser. Reuse a local persistent browser profile when present; never publish, copy, or commit that profile.
2. Open Jobright's Agent area. Verify sign-in, intended profile, company, role, and authorized queue. Ask the user to sign in only when reusable authentication is absent or expired.
3. Resolve local preferences and the Excel tracker. Build one compact duplicate index per batch. Block automatic reapplication for completed or uncertain matches.
4. For each job, record `投遞中`; handle expired, closed, or duplicate items; resolve saved customization choices; then enter the employer flow.
5. Fill Trusted or Derived answers only. Ask one precise question for a material Unknown or conflict, then offer to save the answer locally.
6. For email verification, search the connected matching mailbox automatically after 10–15 seconds and continue for at most 60 seconds. Fill a fresh matching code without exposing it. Pause after the time limit or for CAPTCHA/non-email MFA.
7. Before submit, verify company, role, documents, required fields, material answers, and consent. Submit once.
8. Mark `已申請` only from employer confirmation text, a role-specific application id, a strict matching confirmation email, or the user's exact success report. Otherwise record `待確認`, do not retry, and do not mark Jobright applied.

## Token discipline

- Snapshot only after navigation, modal changes, or stale references; extract targeted lines from saved snapshots.
- Batch deterministic fields and return compact verification values, not page dumps.
- Keep one short state record per job: company, role, id/url, tracker row, blocker, and evidence.
- Never print secrets, verification codes, full resumes, full worksheets, or whole pages.

## Report

Return counts and names for submitted, skipped, paused, expired, and failed jobs. Never include credentials, codes, tokens, or sensitive answer values.
