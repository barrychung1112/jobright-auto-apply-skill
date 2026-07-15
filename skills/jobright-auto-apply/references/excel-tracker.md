# Portable Excel Duplicate Guard

Use before the first job in a batch and whenever writing application status.

**Required sub-skill:** use `spreadsheets:Spreadsheets` for workbook mutation/verification. Prefer existing helper scripts such as `scripts/tracker_guard.py` or workspace tracker helpers instead of reimplementing workbook logic.

## Resolve tracker

Never hardcode an absolute user path in the skill. Resolve in order:

1. task-supplied path;
2. `JOBRIGHT_TRACKER_PATH`;
3. `.codex/jobright-auto-apply.json`;
4. bounded exact-name discovery for `job_application_tracker.xlsx` under workspace/user document sync roots.

If multiple files are found, ask. If none exists, ask before creating one.

## Workbook contract

Require sheets: `Applications`, `Summary`, `Run Log`. Match columns by normalized header, never fixed letters. Preserve rows, formulas, styles, and sheet names.

Add these `Applications` headers only if missing: `Employer Job ID`, `Job URL`, `Application Key`, `Application Source`.

If `Run Log` lacks transition fields, append: `Action`, `Company`, `Role/Team`, `Evidence Type`, `Attempt ID`.

## Duplicate gate

Build one compact index per batch. Check in order:

1. normalized company + exact employer job ID/requisition;
2. canonical job URL without tracking params;
3. normalized company + normalized role/team.

Levels 1-2 are hard duplicates. Level 3 is hard unless job IDs/URLs conflict. Company-only match is a warning, not proof. Any completed or uncertain existing row blocks automatic reapplication.

## Status transitions

- Before employer activity: record `投遞中`.
- After browser/Gmail/user-observed confirmation: record `已申請`.
- If submit may have happened but confirmation is absent: record `待確認`; block retry.
- If stopped safely before submit: record skipped/unfinished and rerun duplicate gate before resuming.

Append a `Run Log` row for each transition with time, company, role, action, evidence type, uncertainty, and attempt id.

## Save and verify

Export to a temp file in the same directory, then replace the target only after export succeeds. Reopen and verify affected row, summary counts/formulas, table ranges, latest log row, and formula-error scan for `#REF!`, `#DIV/0!`, `#VALUE!`, `#NAME?`, `#N/A`.

If workbook is locked, missing required sheets, cannot be written, or fails verification, stop before further application activity. Never create an untracked alternative workbook silently.

## Low-token operation

Resolve/import once per batch. Keep only compact duplicate index and current matched rows in context. Report counts, matched keys, and conflicts without printing worksheets.
