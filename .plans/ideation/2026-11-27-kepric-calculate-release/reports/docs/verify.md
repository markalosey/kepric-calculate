<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — docs/verify

**Route:** kepric-calculate-release (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-11-28T17:47:58Z |
| 2 | report | kensho | 2026-11-28T17:50:11Z |
## Reported by kensho — 2026-11-28T17:50:11Z

kensho's verification report — packet docs/verify (the tree read-only; the instruments fired; zero divergences).

LEG 1 — THE QUICKSTART TRACE (:12, :18-19): VERIFIED.
Fired: calculate add a=2 b=3 → {"op": "add", "args": {"a": "2", "b": "3"}, "result": 5}
README :12 and :19's shown outputs: byte-equal — 0 bytes differ (the args' string forms "2"/"3" exact, spacing exact).
The same fire prices :48: the MCP envelope's line member, unescaped, is the fired trace line + "\n" — the same bytes at every surface.
Surface note (named, not bent): fired through this seat's calculate instrument (the MCP wrapper); the CLI and -m forms run the one engine — the -m form's own console emission not separately re-fired (no shell at this seat).

LEG 2 — THE DOCTRINE BLOCK (:28-31): VERIFIED.
Fired: calculate divide a=1 b=0 → stdout byte-empty; stderr verbatim:
REFUSED
Expected: a nonzero divisor b (a number)
Found: b='0' — division by zero is mathematically impossible; no number is the quotient of n / 0
Next-action: pass a nonzero b, or reformulate the derivation (the boundary is arithmetic and counting only)
README :28-31: four lines byte-equal — 0 bytes differ; the em-dash after b='0' exact. (:24's exit-1 claim is unobservable at the MCP surface — outside this leg's byte-diff, named.)

LEG 3 — THE 30-OP TABLE, FIVE ROWS SPOT-CHECKED (:62-91 vs engine.py:1090-1216): VERIFIED.
Picks: add (early), wilson + chisquare (the pair-forms), binom-test (the enum form), shuffle (late, the list form).
:62 "a + b — the sum of two numbers" = engine.py:1091 ✓
:80 "the Wilson score interval [lo, hi] of k in n at z" = :1163 ✓
:89 "the goodness-of-fit [statistic, df] of observed vs expected" = :1205 ✓
:81 "the exact binomial tail p of k in n at p (one or two sided)" = :1169 ✓
:90 "the deterministic permutation of a JSON array under a seed" = :1210 ✓
Five-for-five byte-equal; the full subparser table read counts 30 parsers ↔ 30 README rows — the census consistent.

LEG 4 — THE CONFIG CLAIMS, priced against packaging/verify's certified receipts (no re-fire): VERIFIED.
[mcp] extra — README :39/:55 ↔ pyproject:73 mcp = ["ouncemcp"] (certified: 'mcp = ["ouncemcp"] (:73)') ✓
Console scripts — README :40 ↔ pyproject:79-80 both forms (certified: 'BOTH forms (:79-80)', entry symbols sealed on disk) ✓
Floor — README :56 "Python >= 3.11" ↔ pyproject:37 requires-python = ">=3.11" (certified) ✓
Zero-dep — README :55 "dependencies = []" ↔ pyproject:61 (certified: 'PRESENT-AND-EMPTY at :61') ✓
All four pins cross-read on disk this run (pyproject.toml:37, 61, 73, 79-80).

VERDICT: all four legs verified — zero divergences; every compared artifact byte-equal, a single byte's difference never found.
