<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — engine-patch/nan-guard

**Route:** kepric-calculate-release (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-11-29T06:27:07Z |
| 2 | report | jikko | 2026-11-29T06:31:25Z |
## Reported by jikko — 2026-11-29T06:31:25Z

engine-patch/nan-guard REPORT (jikko, 2026-11-29 — one file, 2 hunks, 4 lines, LINE-NEUTRAL at 1,421; the FIRST canonical engine evolution under the inversion): THE CURE — math.isinf → not math.isfinite at the two emission guards: _emit :132 ('isinstance(result, float) and math.isinf(result)' → 'isinstance(result, float) and not math.isfinite(result)') + _emit_pair :168 (the same form at value); the docstrings truthed (the five-field law's Refuses-when load-bearing: 'the inf guard only' → 'the non-finite guard only' — :127 and :159; word-substitution, line-neutral, the 120 bar held); THE REFUSAL TEXTS UNCHANGED (priced: the doctrine clause 'outside the representable numeric range' already covering NaN truthfully; re-texting would change the reachable inf path's bytes — the same-inputs-same-bytes law); no test pins these strings (checked). THE READ-BACKS: the guards' refusal bodies byte-identical (:133-137, :169-173); the behavior named (inf refused exactly as before; NaN now refused — isfinite(NaN) false, the hole closed; the isinstance short-circuit preserved — no OverflowError regression on huge ints). THE FINDINGS: ruff all checks passed; pyright 0 errors 0 warnings 0 informations; zero ignores. THE VIEW DIVERGENCE — THE DATUM: the derived view still carrying math.isinf at its :132/:168 (verified by grep, deliberately untouched) — the first view divergence, BY DESIGN (named at the REL-5 composition; the family ask the retirement path). NOT DONE: the other four isinf uses (the parse layer :108, the compute pre-division layers :376/:401/:422 — the defending layers, out of scope); the derived view not regenerated; the instruments not run by this seat (the coordinator's); no store writes.
