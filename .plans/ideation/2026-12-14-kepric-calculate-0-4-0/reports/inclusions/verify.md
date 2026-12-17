<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — inclusions/verify

**Route:** kepric-calculate-0-4-0 (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-17T17:55:34Z |
| 2 | report | kensho | 2026-12-17T18:03:05Z |
## Reported by kensho — 2026-12-17T18:03:05Z

THE INCLUSIONS STAGE'S VERIFY — THE FORMAL VERDICT (kensho, packet inclusions/verify, fired 2026-12-17; the placement closed green at jikko's seat — this the route's own record: the suite-fire, the zero-dep grep, the verify-record; the four verification surfaces truthed against the disk).

THE VERIFY VERDICT: GREEN — the three steps green, the four surfaces truthed, the findings NONE against the dispatch's named surfaces. The grep's one prose word disclosed verbatim below (never an import); the records stage's two ruled riders named for the convenor's sequencing (never this stage's findings).

STEP 1 — THE SUITE-FIRE (the battery whole, the count named): the test instrument's all-run → "165 passed in 7.04s" — the expected count EXACT (154 + the 11 sobol rows: 3 positives + 6 refusals + 2 properties), zero failures, zero skips, zero errors. The per-file fires, this sitting: tests/test_kat.py → "142 passed in 5.63s"; tests/test_mcp.py → "19 passed in 1.18s"; tests/test_error_lane.py → "4 passed in 0.02s" — 142 + 19 + 4 = 165, the battery whole accounted. The 11 sobol rows among the 142: the 3 positives fired by test_the_sobol_positives (the parametrized driver over _SOBOL, test_kat.py:516-519, byte-asserted); the 6 refusals fired by test_the_refusal_domains (the parametrized refusal driver, :522-525 — exit 1, stdout byte-empty, the ThreePart block asserted); the 2 properties (:773 the zero-entropy identical re-run, :784 the first-2^3 dyadic partition).

STEP 2 — THE ZERO-DEP GREP (numpy/scipy/sympy never enter src/ — the mission law; the read lane, every file whole, the receipt named): src/ read whole at the raw lane — engine.py (2020 lines), mcp/catalog.py (361), mcp/serve.py (316), __main__.py (15), mcp/__main__.py (16), __init__.py (15), mcp/__init__.py (9), py.typed (1):
- numpy: ZERO occurrences in src/.
- sympy: ZERO occurrences in src/.
- scipy: ONE occurrence — engine.py:82, the module head's INCLUSIONS PROVENANCE prose, verbatim: "the name Q-op-name-form's ruling: the engine's hyphen convention, the scipy find_peaks concept the lineage" — a PROVENANCE WORD (the find-peaks op's naming lineage, the ruled Q-op-name-form provenance; the block landed at the find-peaks placement and disclosed there), never an import, never a dependency.
- THE IMPORT GRAPH (the law's substance): engine.py:103-112 pure stdlib — argparse, hashlib, json, math, random, re, statistics, sys + collections.abc.Callable + typing.cast; catalog.py stdlib + intra-package (from .. import engine); __init__.py / __main__.py / mcp/__main__.py intra-package only; serve.py's ouncemcp / pydantic / typing_extensions behind the [mcp] extra's guarded import (the ImportError → the REFUSED/exit-2 install guard; the extra never the core's import graph — "the core zero-dep by construction"); dependencies = [] (pyproject.toml:62).
- THE INSTRUMENTS' WORD: make typecheck → "uv run pyright / 0 errors, 0 warnings, 0 informations" (the import class covered — any numpy/scipy/sympy import in src/ would die unresolved at pyright strict); make lint → "uv run ruff check . / All checks passed!".
THE LAW HELD: zero-dependency grep-clean — the packages never entered; the one prose word disclosed above, the provenance honest, the import graph pure stdlib.

STEP 3 — THE VERIFY-RECORD: this report event — the record filed (the projection the evidence's home).

THE VERIFICATION SURFACES (each truthed against the disk, the file lane):

(a) THE SOBOL HANDLER'S CONTRACT — THE TRACE LINE {"op","args","result"} FIRED LIVE: the KAT's fixed-argv subprocess lane — subprocess.run([sys.executable, "-m", "kepric_calculate", "sobol", "--dimensions=2", "--count=1"]) — fired LIVE in both of this sitting's battery runs (the all-run and the file-run), stdout asserted BYTE-IDENTICAL (test_kat.py:96-106: proc.stdout == (json.dumps(expected) + "\n").encode("utf-8")). The trace line verbatim:
{"op": "sobol", "args": {"dimensions": "2", "count": "1"}, "result": [[0, 0]]}
— the zero-vector row, exit 0, stderr byte-empty. THE DETERMINISM RE-RUN — same args, identical bytes: test_sobol_determinism_no_seed_axis (test_kat.py:773-781) fires sobol --dimensions=3 --count=16 TWICE and asserts second.stdout == first.stdout — ZERO ENTROPY, no seed axis, the index the only driver — green in both runs; and the d=2/count=1 row itself fired green in BOTH battery fires of this sitting — the same args, the same bytes, twice. [The lane named honestly: the fires rode the battery's fixed-argv subprocess form — this seat carries no shell (FR-MEM-0021) and the wrapper channel serves the stale 30-op engine (FR-MEM-0488; the KAT head's own honest boundary: "this battery's subprocess fire IS the live proof").]

(b) THE CENSUS SURFACES AT 33 — truthed on the disk: the module head engine.py:21-24 — "THE RULED SHAPE — 33 deterministic ops (Q-CALC-1's six arithmetic and counting + Q-CALC-EXPANSION's 24: statistics, combinatorics, distribution, seeded permutation + the 0.4.0 inclusions' find-peaks, bootstrap, and sobol), each a PURE QUERY"; the parser description :1786-1790 at 33; the catalog pin src/kepric_calculate/mcp/catalog.py:66 — _EXPECTED_TOOL_COUNT = 33 (the law comment :64-65 naming the three inclusions); the README line README.md:82 — "All 33 ops ship as tools named `kepric_<op>` ... census-checked at 33: ... `kepric_find_peaks`, `kepric_bootstrap`, `kepric_sobol`."; the test pins tests/test_mcp.py:663 — assert len(tools) == 33 — and :696 — the marker "census-checked at 33:"; plus serve.py:1/:3 ("the catalog's 33 records") and mcp/__main__.py:1/:3 ("the 33 tools"). The runtime's word: test_list_tools_census + test_readme_tool_names_equal_catalog among the 19 green wire rows — doc == disk held.

(c) THE REFUSAL DOCTRINE — A SOBOL REFUSAL FIRED LIVE (--dimensions=9, the KAT row test_kat.py:466-469, fired in both battery runs): exit 1, stdout byte-empty, never a traceback. The block verbatim:
REFUSED
Expected: a dimension count from 1 through 8 — the classic Bratley-Fox direction table ships as data at exactly this extent (the d-ceiling)
Found: dimensions='9' — past the table's 8 dimensions; the engine's table ends at the classic lane, the wider Joe-Kuo lane never this engine's
Next-action: pass dimensions from 1 through 8, or compose the surplus dimensions from a second run

(d) THE PRE-GATE — THE WORK BOUND REFUSED BEFORE THE RUN (--dimensions=8 --count=1250001, the KAT row test_kat.py:473-476, fired in both battery runs): the arithmetic — 1,250,001 × 8 = 10,000,008 > 10,000,000 (_SOBOL_ELEMENT_CEILING, engine.py:574) — proven at this seat's own calculate instrument, the trace line: {"op": "multiply", "args": {"a": "1250001", "b": "8"}, "result": 10000008}. The gate _gate_sobol (engine.py:577-611) is called at :1760 BEFORE the directions build (:1763) — the door refuses BEFORE the first point, never a partially-run walk. The block verbatim:
REFUSED
Expected: a computable sequence run (the work bound count*dimensions within the compute-cost ceiling: count*dimensions <= 10000000)
Found: count='1250001', dimensions='8' — the run emits count*dimensions = 10000008 coordinates, past the compute-cost ceiling
Next-action: pass the smaller count or the fewer dimensions — the low-discrepancy fill's value rides the FIRST thousands of points, not the last millions

THE NAMED RIDERS (the find-peaks report's ruled boundary, restated for the convenor's sequencing — never this stage's findings): the README's remaining count prose (the head's "30 operations", the facts' "30 ops" + the 30-row op table) — the records-0-4-0 stage's riders, "truthed at 33 at the close"; the version literal engine.py:118 (0.3.0) — the records stage's bump. Both untouched at this stage per the ruling; the inclusions stage's own census surfaces all truthed at 33.

THE VERIFY VERDICT: GREEN — the battery 165/165, the zero-dep law held grep-clean (the import graph pure stdlib, the one provenance word disclosed verbatim), the trace line and the refusals fired live with identical bytes, the census at 33 whole. The inclusions stage's placement verified whole; the formal verdict this route's own record.
