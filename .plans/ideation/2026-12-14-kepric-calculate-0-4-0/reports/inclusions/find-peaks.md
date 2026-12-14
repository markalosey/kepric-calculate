<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — inclusions/find-peaks

**Route:** kepric-calculate-0-4-0 (executing) | **Events:** 4 | **Reports:** 2

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-14T18:24:29Z |
| 2 | report | jikko | 2026-12-14T18:35:16Z |
| 3 | dispatch | shinko | 2026-12-14T18:36:28Z |
| 4 | report | jikko | 2026-12-14T18:39:00Z |
## Reported by jikko — 2026-12-14T18:35:16Z

FIND-PEAKS BUILD REPORT (jikko, packet inclusions/find-peaks, 2026-12-14)

STATUS: PRIMARY ACT COMPLETE — find-peaks landed as the engine's 31st op, its KAT rows landing WITH the code. The battery fired through this pack's test instrument at the grown count: 142 rows — 141 PASSED, 1 FAILED, the single failure the RULED INTERIM RED (test_readme_tool_names_equal_catalog: kepric_find_peaks the extra name in the live catalog's set — the README's census line at README.md:82 still enumerates the 30; the dispatch rules the README to the records stage, "never this increment"; the row's cure the records-0-4-0 stage's act at 33). ruff + pyright zero findings each (the 0/0/0 bar held tree-wide; no ignore landed anywhere).

THE LANDED CONTRACT:
- THE RULE: strict interior local maxima — an interior index i (1 <= i <= n-2) is a peak iff values[i] > values[i-1] AND values[i] > values[i+1]; pure comparison, ZERO new primitives (no float conversion, no libm, no accumulation — the int|float elements compared as parsed).
- THE EMISSION: the indices list — the list-form trace line via _emit_list (engine.py:1400), the structural emission shuffle founded (_emit_list's Purpose truthed to name both callers, engine.py:1045-1048).
- THE REFUSAL SET (the route's gate condition, ruled and matched): (1) the array shorter than three — no interior index can exist (engine.py:1381-1395, the interior-impossibility doctrine in _require_numeric_array's shape; the module head's REFUSALS domain list grown, engine.py:65-69); (2) the empty array + the finiteness contract — both riding _require_numeric_array's EXISTING doctrine (engine.py:1378: "the find-peaks of nothing is undefined"; the element gate refuses non-numbers, bools, NaN, Infinity); (3) the shared array contract (not-a-JSON-array, valid-JSON-not-an-array, the 4300-digit parse door, the nesting bound) riding _require_array inside _require_numeric_array — pinned at the class level by the battery's standing door rows. THE DEGENERATE ANSWER: a monotone array at n >= 3 returns the EMPTY indices list — the well-defined empty answer, never a refusal (pinned at the exact n=3 boundary, KAT :238).

FILES TOUCHED (all inside the ruled boundary — the engine src/kepric_calculate/ + the battery tests/):
1. src/kepric_calculate/engine.py — the handler _cmd_find_peaks :1356-1400 (five-field docstring; the fixed method named: strict inequality — a plateau never a peak; the endpoints excluded — a peak needs both neighbors); the parser entry :1550-1552 (the ruled hyphen name, Q-op-name-form's ruling); the parser description census 30 -> 31 :1407-1410; the module head — THE RULED SHAPE 31 (:21-23), the REFUSALS' domain-violation list grown (:65-69), the INCLUSIONS PROVENANCE block added (:74-79); _emit_list's Purpose truthed (:1045-1048).
2. src/kepric_calculate/mcp/catalog.py — _EXPECTED_TOOL_COUNT 30 -> 31 (:66) + its law comment (:64-65); the find-peaks usage-guidance entry (:118 — the walk's guidance guard requires the clause); the census RuntimeError's law-name (:314-315); the current-truth counts (module docstring :1/:4/:8, _build_thunk :164, _census :298/:303).
3. src/kepric_calculate/mcp/serve.py — the seam's docstring counts 31 (:1, :3, :293-294).
4. src/kepric_calculate/mcp/__main__.py — the -m entry's docstring counts 31 (:1, :3).
5. tests/test_kat.py — the KAT rows (below).
6. tests/test_mcp.py — the census pin 30 -> 31 (:663) + its docstring (:660) + the current-truth counts (:6, :9, :32, :73).

THE KAT ROWS LANDED (tests/test_kat.py — the 110-row KAT grown to 119 rows; the priced target ~6-8 met at 8 + the determinism re-run):
- 4 positives (_FIND_PEAKS :233-247, fired by test_the_find_peaks_positives :362-366): [1,3,2,5,4,7,6] -> [1,3,5]; the monotone [1,2,3] -> [] (the ruled well-defined empty answer at the exact boundary); [5,1,3,3,4,1,9] -> [4] (the plateau at 3,3 never a peak — strict >; the global max 9 at the endpoint never a peak; a real peak found); [0.5,1.5,1.0,2.5,2.0] -> [1,3] (floats).
- 4 refusals (_REFUSALS :322-328): --values=[7] and --values=[1,2] (the shorter-than-three class, both members); --values=[] (the empty class, "of nothing is undefined"); --values=[1,NaN,3] (the finiteness contract).
- 1 determinism re-run (test_find_peaks_determinism :511-520, shuffle's own form): the byte-asserted trace + the IDENTICAL RE-RUN — pure comparison, no entropy, no libm.

THE READ-BACK: the built code re-read post-landing — the handler five-field at :1356-1400, the op registered at the parser table :1550-1552, the KAT rows in-form at their cites; the emission path verified by reading the code: _require_numeric_array -> the n<3 gate -> the pure-comparison loop -> _emit_list -> the {"op","args","result"} json.dumps trace line.

THE BATTERY: fired green at the grown count 142 (141 passed) with ONE ruled interim red — test_readme_tool_names_equal_catalog (tests/test_mcp.py:686-702), whose README side is the records stage's rider; every other row green whole: all 119 KAT rows (the floor row among them — ruff + pyright zero-and-zero at the engine + the KAT), the census at 31, the error-lane rows, the MCP seam rows. The formal suite-green verdict at the close is kensho's inclusions/verify increment.

THE BOUNDARY HELD: README.md, pyproject.toml, AGENTS.md untouched (the records stage's riders — the route record names "the README table" as growing per-landing, the dispatch holds it at records; the conflict named here for the convenor's sequencing); no cycle-generated file hand-edited; the zero-dependency law absolute (pure comparison — numpy/scipy/sympy never entered); the version literal at engine.py:102 untouched (0.3.0 — the records stage's bump); chunked diffs throughout (FR-MEM-0010's cure held — seven patches, no single-shot).

NOT DONE (stated plainly): the README's census line + op table + count prose (the records stage); the version bump (the records stage); the seat wrapper's tool-schema regen (the harness's act, never this seat's); bootstrap and sobol (the ruled next, separate increments).
## Reported by jikko — 2026-12-14T18:39:00Z

FIND-PEAKS COMPLETION RIDER — THE README CENSUS-LINE CURE (jikko, packet inclusions/find-peaks re-dispatched, 2026-12-14)

STATUS: PRIMARY ACT COMPLETE — the count-census rider true at growth 31, per the boundary-correction amendment: the README's census line grown to include kepric_find_peaks, the ruled interim red CURED — the battery re-fired GREEN at the grown count 142/142 (test_readme_tool_names_equal_catalog passing; the previous sitting's 141-passed/1-failed record's one red gone).

THE README LINE'S BEFORE/AFTER (README.md:82, the line enumerating the tool names — extended in its own form, never reformatted):
- BEFORE: "`kepric-calculate-mcp` serves the engine over stdio. All 30 ops ship as tools named `kepric_<op>` (hyphens normalized to underscores), generated at every server start from the engine's own subparser table and census-checked at 30: `kepric_add`, ... `kepric_shuffle`, `kepric_derive_seed`." — 30 names.
- AFTER: the same line with three deltas, nothing else touched: (1) "All 30 ops" -> "All 31 ops"; (2) "census-checked at 30:" -> "census-checked at 31:" (the rider's count claims truthed — the line internally true at 31, never a stale count over a grown enumeration); (3) the enumeration extended at the tail in the enumeration's own style — "`kepric_derive_seed`." -> "`kepric_derive_seed`, `kepric_find_peaks`." — the 31st name appended in the parser-table order (find-peaks registered after derive-seed), 31 names total, set-equal the live catalog exactly.

THE ROW'S OTHER HALF (the cure's completion, tests/test_mcp.py — the red row's own file): the marker constant "census-checked at 30:" -> "census-checked at 31:" (:696 — the row's anchor must find the truthed line, else the row stays red in the other direction: zero marker lines); the row's docstring truthed in the same touch (:688 "the 31 kepric_<op> names", :689 "README.md:82 at this sitting" — the stale :47 ref aligned with the dispatch's own cite, :690 the marker quote, :693 "the count's pin (31)"); the module docstring's description of this pin truthed (:29 "the 31 kepric_<op>"). A tree-wide grep confirmed the marker string lived at exactly these two live-code sites — every other hit .plans/ history (the dated-records law, never touched).

THE READ-BACK: the battery re-fired through this pack's test instrument at the grown count: 142 PASSED, 0 failed — 142/142, the ruled interim red (test_readme_tool_names_equal_catalog: kepric_find_peaks the extra name in the live catalog's set) CURED: the README's 31-name enumeration set-equal the live catalog's 31 tool_names, doc == disk. The floor receipts: ruff "All checks passed!" (the whole tree); pyright "0 errors, 0 warnings, 0 informations" — the zero-findings bar held, no ignore anywhere.

THE BOUNDARY HELD: the cure touched ONLY the census line of README.md (:82 — the boundary-correction amendment's scope) and the red row's file (tests/test_mcp.py); the README's other count surfaces (:12 "30 operations", :19 "the same 30 operations", :116 "30 ops" + the op table :118-149, no find-peaks row yet) remain the records-0-4-0 stage's riders — truthed at 33 at the close, never this increment's; the version literal untouched; no cycle-generated file hand-edited; nothing dispatched.

NOT DONE (stated plainly): the README's remaining count prose + the op-table row (the records stage); the version bump (the records stage); bootstrap and sobol (the ruled next increments).
