<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — security/boundaries

**Route:** kepric-calculate-release (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-11-28T17:54:29Z |
| 2 | report | keisan | 2026-11-28T18:13:42Z |
## Reported by keisan — 2026-11-28T18:13:42Z

security/boundaries REPORT (keisan, 2026-11-28 — the boundary table, READ-ONLY, every receipt verbatim): THE WALL IS NOT FLOAT64 OVERFLOW — the engine is Python bigint; 2^1024 computes exactly (309 digits). THE TRUE WALL: Python's sys.set_int_max_str_digits() default of 4300 DIGITS AT EMISSION — the boundary pinned precisely: power a=2 b=14284 computes (4300 digits, at the cap); b=14285 refuses. THE CLASSES: (1a) power a=10 b=10000 → REFUSED but UNCAUGHT: ValueError: Exceeds the limit (4300 digits) for integer string conversion — a RAW TRACEBACK at _emit, <1s; (1b) power a=2 b=1000 → computed-honest (the full 302-digit result returned); (1c) power 2^1023/2^1024 → both computed (the bigint, not float64); (2a) factorial n=10000 → REFUSED at emission (the same cap — 35660 digits computed then killed at string conversion), <1s; (2b) factorial n=100000 → the same, ~2-3s (the compute ran before the refuse — no hang); (2c) log-factorial n=100000 → computed-honest (1051299.221899122 — the log-space lane's safe form, sub-second); (3) sum 1000 elements → 500500 exact (the integrity check 1000·1001/2 ✓), <1s; (4) shuffle 1000 elements seed=1 → the full permutation returned, <1s; (5) combination n=10000 k=5000 → the full 3008-digit bigint under the cap, returned in full, <1s; (6) derive-seed 1000 chars → computed-honest, <1s. THE SECURITY POINT: the refusals at the cap are LOUD BUT UNCAUGHT — the cap leaks as a raw traceback (ValueError), not a doctrine-shaped ThreePart block: clean in cost (instant, never a hang) but NOT CLEAN IN SHAPE — THE ONE FINDING: this refusal class bypasses the envelope. No resource-exhaustion vector found: every op, computing or refusing, landed <3s wall-time; the log-space lane the safe form at scale.
