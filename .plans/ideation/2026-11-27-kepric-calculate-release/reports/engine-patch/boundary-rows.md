<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — engine-patch/boundary-rows

**Route:** kepric-calculate-release (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-11-29T09:59:16Z |
| 2 | report | jikko | 2026-11-29T10:04:09Z |
## Reported by jikko — 2026-11-29T10:04:09Z

engine-patch/boundary-rows REPORT (jikko, 2026-11-29 — one file, one hunk, +21 lines, no findings; the suite 121 passed in 4.80s — 119 + 2 exactly as expected; ruff all checks passed; pyright 0 errors 0 warnings 0 informations; zero ignores): THE TWO ROWS (:512-530, between power's wall row and the sum catch): (1) test_the_factorial_boundary_emit — power's wall form: the expected derived IN-PROCESS (math.factorial(1558) — the same stdlib call the engine's _cmd_factorial makes, exact-int and platform-stable, the FR-MEM-0501 platform law carried in the docstring): factorial --n=1558 → the maximal legal factorial emitted (the 4300-digit result, the estimate ~4299.38 below the cap, the true result exactly 4300 digits); (2) test_the_factorial_boundary_refusal — the _assert_refused form, the three ruled signatures ('estimated' + 'past the 4300-digit emission cap' + 'log-factorial'): factorial --n=1559 → the door's estimated-digits block, the log-space lane the Next-action. THE BOUNDARY CORROBORATED (the calculate traces + the engine's band at :393): n=1558 → log-factorial 9899.699087912817 / ln(10) = 4299.384686383191 (below 4300+1e-6, the gate passes, the true result exactly 4300 digits — floor 4299.38 + 1); n=1559 → 4302.57753249838 (past cap+band; the door's Found carrying 'estimated 4.3e+03 digits', the Next-action the log-space lane). THE CHOICES: the placement adjacent to power's wall row (the factorial band edge grouped with its power twin); the emit row's in-process derivation the house form. NOT DONE: no other edits; no store writes.
