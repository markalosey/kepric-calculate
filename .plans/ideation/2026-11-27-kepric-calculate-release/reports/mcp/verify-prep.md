<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — mcp/verify-prep

**Route:** kepric-calculate-release (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-11-28T16:50:48Z |
| 2 | report | jikko | 2026-11-28T16:52:18Z |
## Reported by jikko — 2026-11-28T16:52:18Z

mcp/verify-prep REPORT (jikko, 2026-11-28): THE DEPRECATION CURE LANDED — one hunk, tests/test_mcp.py, helper _input_schema: the eager tuple+loop (the candidates tuple built in one expression, every element evaluated at construction — the legacy getattr firing unconditionally even when the v2 name succeeded) → THE LAZY FALLBACK: the v2 input_schema read unconditionally; the deprecated inputSchema touched ONLY on a v2 miss (the if schema is None guard — the short-circuit the cure; a miss never happens on the installed rc). The docstring law preserved (five fields; the Purpose parenthetical truthed — 'the v2-first order keeps the warning clear' was the false claim under the eager tuple; now 'the deprecated name touched only on a v2 miss keeps the warning clear'; the Provenance names the cure: mcp/verify-prep, 2026-11-28). THE DICT-MEMBER FALLBACK untouched (lines 197-201, byte-identical; the call sites' contract unchanged). THE READ-BACK: :192 the v2-first read; :193-194 the conditional miss-branch; :195-196 the isinstance return; the diagnosis confirmed in the code (the tuple-construction-time evaluation named). ZERO FINDINGS from the apply; no test/lint run (the coordinator runs the instruments — never the verifier of my own work); no other edits; no store writes.
