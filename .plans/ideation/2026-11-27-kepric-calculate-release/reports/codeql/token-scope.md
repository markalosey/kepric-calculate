<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — codeql/token-scope

**Route:** kepric-calculate-release (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-11-29T06:11:42Z |
| 2 | report | jikko | 2026-11-29T06:11:55Z |
## Reported by jikko — 2026-11-29T06:11:55Z

codeql/token-scope REPORT (jikko, 2026-11-29 — two hunks, two files, plus the comment truthing; zero findings across all applies): THE FINDING (the live CodeQL receipt, the actions leg): 'Actions job or workflow does not limit the permissions of the GITHUB_TOKEN. Consider setting an explicit permissions block, using the following as a minimal starting point: {contents: read}'. THE STATE PRICED: ci.yml carrying NO permissions block (the token unscoped); release.yml carrying the publish job's id-token: write alone (no broader block — the build/test jobs unscoped); codeql.yml ALREADY carrying the fix (the re-composition's H3: contents: read + security-events: write — the finding's template). THE CURE: (1) ci.yml — the top-level block added after the on: block ('THE TOKEN SCOPED (the CodeQL actions-leg finding's cure, 2026-11-29): contents: read — every ci job read-only against the repo'; permissions: contents: read; 166 → 170 lines) — covering test/lint/typecheck/no-extra/mcp-check (all checkout-plus-read legs); (2) release.yml — the same top-level block ('contents: read the default for all jobs — a job's own block replacing it, never merging (publish: id-token: write alone)'; 98 → 102 lines) — THE PUBLISH JOB'S REPLACE SEMANTICS CONFIRMED UNCHANGED: its own block (id-token: write) byte-identical, replacing the workflow-level for that job (never merging) — exactly as composed; (3) THE STALE COMMENT TRUTHED (the doc-truthing law, found same-sitting): release.yml:31-35 — 'No permissions block — the restricted default' → 'No permissions block — the workflow-level contents: read inherited (this job and test-the-wheel from the top-level block; the CodeQL actions-leg finding's cure, 2026-11-29); id-token: write lives ONLY on the publish job (its own block replacing the inheritance with id-token: write alone, never merging — the corpus's scoping law)' (the file 102 → 105 lines). THE READ-BACKS: both blocks top-level at column 0, blank-separated, the YAML well-formed; the publish job's block intact; the finding's template satisfied at all three workflows (codeql.yml standing + the two cured). THE FINDINGS' STATE: zero on all applies. NOT DONE: no other edits; no store writes.
