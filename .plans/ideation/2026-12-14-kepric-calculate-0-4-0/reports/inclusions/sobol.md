<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — inclusions/sobol

**Route:** kepric-calculate-0-4-0 (executing) | **Events:** 33 | **Reports:** 15

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-14T19:38:31Z |
| 2 | dispatch | shinko | 2026-12-14T20:05:12Z |
| 3 | dispatch | shinko | 2026-12-17T15:09:50Z |
| 4 | dispatch | shinko | 2026-12-17T17:08:39Z |
| 5 | report | jikko | 2026-12-17T17:09:38Z |
| 6 | dispatch | shinko | 2026-12-17T17:10:16Z |
| 7 | report | jikko | 2026-12-17T17:10:55Z |
| 8 | dispatch | shinko | 2026-12-17T17:11:31Z |
| 9 | report | jikko | 2026-12-17T17:12:37Z |
| 10 | dispatch | shinko | 2026-12-17T17:13:00Z |
| 11 | report | jikko | 2026-12-17T17:19:34Z |
| 12 | dispatch | shinko | 2026-12-17T17:20:54Z |
| 13 | report | jikko | 2026-12-17T17:25:18Z |
| 14 | dispatch | shinko | 2026-12-17T17:26:02Z |
| 15 | report | jikko | 2026-12-17T17:26:39Z |
| 16 | dispatch | shinko | 2026-12-17T17:27:01Z |
| 17 | report | jikko | 2026-12-17T17:28:58Z |
| 18 | dispatch | shinko | 2026-12-17T17:29:20Z |
| 19 | report | jikko | 2026-12-17T17:30:30Z |
| 20 | dispatch | shinko | 2026-12-17T17:30:53Z |
| 21 | report | jikko | 2026-12-17T17:31:48Z |
| 22 | dispatch | shinko | 2026-12-17T17:32:01Z |
| 23 | report | jikko | 2026-12-17T17:32:53Z |
| 24 | dispatch | shinko | 2026-12-17T17:33:15Z |
| 25 | report | jikko | 2026-12-17T17:38:02Z |
| 26 | dispatch | shinko | 2026-12-17T17:38:24Z |
| 27 | report | jikko | 2026-12-17T17:44:49Z |
| 28 | dispatch | shinko | 2026-12-17T17:45:27Z |
| 29 | report | jikko | 2026-12-17T17:47:14Z |
| 30 | dispatch | shinko | 2026-12-17T17:47:29Z |
| 31 | report | jikko | 2026-12-17T17:50:03Z |
| 32 | dispatch | shinko | 2026-12-17T17:50:17Z |
| 33 | report | jikko | 2026-12-17T17:55:06Z |
## Reported by jikko — 2026-12-17T17:09:38Z

STEP 1 of 12 (the progressive placement protocol) — the direction-table + pre-gate + helper insertion: APPLIED.

THE RECEIPT: patch apply on src/kepric_calculate/engine.py — 1 hunk, applied cleanly at the stated coordinates (@@ -542,14 +542,114 @@), no mechanical adjustment needed (the diff verbatim, first-try placement, content untouched).

THE READ-BACK (the file re-read, the disk the truth): _SOBOL_TABLE present at line 557 with its 8 tuples (lines 558-565, the Bratley-Fox d<=8 literals); _SOBOL_MAXCOL = 30 at line 567; def _gate_sobol at line 572 (the pre-gate, five-field docstring); def _sobol_directions at line 608 with the degree-0 branch inside (line 636, ms = [initial[0]] * _SOBOL_MAXCOL); the file's total line count 1916 — the expected 1816 + 100, exact.

THE FINDINGS RIDING THE APPLY (disclosed, not cured at this seat — zero decisions, the content never changes one character): ruff E501 at engine.py:595 (126 > 120 — the design's own verbatim f-string line inside _gate_sobol's expected block; a re-flow is a content change, outside this seat's powers — it rides to the design seat); pyright reportUnusedFunction on _gate_sobol (line 572) and _sobol_directions (line 608) — the seam's disclosed transients: the callers land in the sequence's later steps (the handler and the registration), cured by the sequence's end. No ignores added (the zero-ignore law); nothing else touched.
## Reported by jikko — 2026-12-17T17:10:55Z

STEP 2 of 12 (the progressive placement protocol) — the _cmd_sobol handler: APPLIED.

THE RECEIPT: patch apply on src/kepric_calculate/engine.py — 1 hunk, applied cleanly at the stated coordinates (@@ -1679,4 +1679,98 @@, the bootstrap tail pre-verified at :1679), NO mechanical adjustment (the diff verbatim, first-try placement, content untouched).

THE READ-BACK (the file re-read, the disk the truth): def _cmd_sobol present at line 1682 with the five-field docstring (Purpose :1685, Refuses when :1699, Re-run :1704, Touches :1707, Provenance :1708); _gate_sobol called inside at :1754; _sobol_directions called inside at :1757; the file's total line count 2010 — the expected 1916 + 94, exact.

THE FINDINGS RIDING THE APPLY (disclosed, not cured at this seat — zero decisions, the content never changes): ruff E501 at engine.py:595 (unchanged from step 1 — the design's own verbatim f-string line inside _gate_sobol's expected block; rides to the design seat); pyright reportUnusedFunction on _cmd_sobol (line 1682) — the same seam transient as step 1's pair: the parser registration lands in the sequence's later step, cured by the sequence's end. No ignores added (the zero-ignore law); nothing else touched.
## Reported by jikko — 2026-12-17T17:12:37Z

STEP 2b of 12 (the E501 micro-cure) — the pre-gate's expected f-string re-flowed: APPLIED.

THE RECEIPT: patch apply on src/kepric_calculate/engine.py — 1 hunk, applied cleanly at the stated coordinates (@@ -594,4 +594,5 @@).

THE ADJUSTMENT (mechanical only, the content verbatim): the dispatch's diff carried its three context lines without the unified-diff leading marker space (the -/+ lines correctly marked); the one marker space prepended to each context line to satisfy the patch format — the removed line and the two added lines byte-identical to the dispatch, not one character of content changed.

THE READ-BACK (the file re-read, the disk the truth): :595 `f"(the work bound count*dimensions within the compute-cost ceiling: "` at 82 chars; :596 `f"count*dimensions <= {_SOBOL_ELEMENT_CEILING})"` at 60 chars — both under the 120 line-length law; the file's total line count 2011 — the expected 2010 + 1, exact.

THE RUFF RECEIPT (the instrument fired): `uv run ruff check .` → "All checks passed!" — E501 at :595 DEAD, the receipt the dispatch named; zero findings across the tree.

THE RIDING TRANSIENT (disclosed, not cured at this seat — zero decisions): pyright reportUnusedFunction on _cmd_sobol (line 1683, shifted +1 by this hunk) — the same seam transient as steps 1-2: the parser registration lands in the sequence's later step, cured by the sequence's end. No ignores added (the zero-ignore law); nothing else touched.
## Reported by jikko — 2026-12-17T17:19:34Z

STEP 3 of 12 (the module-head truths — the RULED SHAPE 33, the REFUSALS domains grown, the PROVENANCE whole): APPLIED.

THE RECEIPT: patch apply on src/kepric_calculate/engine.py — 3 hunks, applied cleanly at the stated coordinates (@@ -21,4 +21,4 @@, @@ -65,7 +65,9 @@, @@ -77,8 +79,11 @@).

THE ADJUSTMENTS (mechanical only, the content verbatim — not one character changed): (1) the context lines' leading marker spaces restored from the disk's true bytes (the prompt's rendering stripped them — hunk 2's five, hunk 3's six); (2) hunk 2's old line 'resample is itself, and the bootstrap's B*n work bound past the compute' restored as a REMOVED line — the rendering showed it context-like, but the hunk's own counts (old 7 -> new 9) pin it removed alongside 'ceiling) refuses naming the domain'; (3) hunk 3's header new-count corrected +79,12 -> +79,11 — the hunk's content is 6 context + 2 removed + 5 added = 11 new lines (the rendered '+12' a transcription drift; the paragraph complete, nothing missing; the counts-are-checksums law demanded the correction).

THE READ-BACK (the file re-read, the disk the truth): (a) :21-24 'THE RULED SHAPE — 33 deterministic ops (Q-CALC-1's six arithmetic and counting + Q-CALC-EXPANSION's 24: statistics, combinatorics, distribution, seeded permutation + the 0.4.0 inclusions' find-peaks, bootstrap, and sobol), each a PURE QUERY:'; (b) the REFUSALS DOMAIN-violation entry (:65-73) carries the sobol domains — 'the sobol's dimensions past the classic table's d-ceiling, its non-positive count, or its count*dimensions work bound past the same ceiling'; (c) the INCLUSIONS PROVENANCE (:79-89) — 'sobol LANDED third (the zero-entropy low-discrepancy sequence, the classic direction-number table at d <= 8 — the engine's first value-GENERATING op, the prior art captured and verified at the sobol-prior-art store); the census grows per landing (30 -> 31 -> 32 -> 33 here).'

THE LINE COUNT: 2016, NOT the dispatch's expected 2014 — the dispatch's own three hunk headers net +5 (hunk 1: 4 -> 4 = 0; hunk 2: 7 -> 9 = +2; hunk 3: 8 -> 11 = +3), and 2011 + 5 = 2016 on disk; the '2011 + 3' expectation omitted hunk 2's +2 (an arithmetic slip in the expectation, not in the landing — every content truth exact).

THE RIDING TRANSIENT (disclosed, not cured at this seat — zero decisions): pyright reportUnusedFunction on _cmd_sobol at :1688 — the same seam transient as steps 1-2b (the handler awaits its parser registration, a later step of the sequence); this step's three hunks touch only the head prose (:21-:89). No ignores added (the zero-ignore law); nothing else touched.
## Reported by jikko — 2026-12-17T17:25:18Z

STEP 4 of 12 (the parser description 33 + the registration live): APPLIED.

THE RECEIPT: patch apply on src/kepric_calculate/engine.py — 2 hunks, applied cleanly, the patch's own checks zero findings.

THE ADJUSTMENT (mechanical only, the content verbatim — not one character changed): both hunk headers re-located +1 — the dispatch's @@ -1782,10 +1782,10 @@ corrected to @@ -1783,10 +1783,10 @@ and its @@ -1939,3 +1939,7 @@ to @@ -1940,3 +1940,7 @@ (the disk pre-read truthed the drift: each hunk's first context line one line LATER than the stated start — parser = argparse.ArgumentParser( at :1783, the --seed add_argument at :1940; the prose coordinates ":1782-:1791"/":1939-:1941" each one early; the hunk counts 10/10 and 3/7 unchanged — the counts-are-checksums law held). The context lines' leading marker spaces were present in this rendering — no restoration needed.

THE READ-BACK (the file re-read, the disk the truth): the description truthed — :1786 "pure-query arithmetic and counting (Q-CALC-1) — 33 " and :1790 "find-peaks, bootstrap, and sobol)"; the registration live — :1942 add_parser("sobol", ...) with :1943 the --dimensions flag and :1944 the --count flag and :1945 set_defaults(handler=_cmd_sobol), sitting between bootstrap's set_defaults (:1941) and return parser (:1946); the file's total line count 2020 — the expected 2016 + 4, exact.

THE DISCLOSED SEAM (unchanged, per the dispatch): test_mcp's census pin (still 32) RED until step 9 truths it; the pyright unused-_cmd_sobol transient cures at this registration (the reference landed). Nothing else touched.
## Reported by jikko — 2026-12-17T17:26:39Z

STEP 5 of 12 (the README census line at 33) — APPLIED.

THE RECEIPT: patch apply on README.md — 1 hunk, applied cleanly at the stated coordinate (@@ -82 +82 @@), NO mechanical adjustment (the diff verbatim, first-try placement; the disk pre-read truthed the coordinate — the removed line matched the disk byte-for-byte; the hunk carries no context lines, so no marker-space restoration needed; content untouched, not one character changed). The patch's own checks: zero findings.

THE READ-BACK (the file re-read, the disk the truth): :82 carries all three deltas — "All 33 ops ship as tools named", "census-checked at 33:", and the enumeration's tail "`kepric_find_peaks`, `kepric_bootstrap`, `kepric_sobol`." (the sobol entry appended after kepric_bootstrap, the enumeration's own style); the file's total line count 152 — the expected unchanged count (one line replaced), exact; EOL LF, size 12644 bytes (+16 from the pre-read's 12628 — the two census deltas plus the appended entry).

Nothing else touched. The disclosed seam unchanged from step 4 (test_mcp's census pin stays RED until step 9 truths it — this step touches README.md only).
## Reported by jikko — 2026-12-17T17:28:58Z

STEP 6 of 12 (the catalog riders at 33) — the seven hunks on src/kepric_calculate/mcp/catalog.py: APPLIED.

THE RECEIPT: patch apply — 7 hunks, applied cleanly at the stated coordinates (@@ -1,4 +1,4 @@, @@ -8,3 +8,3 @@, @@ -64,3 +64,3 @@, @@ -120,2 +120,3 @@, @@ -165,3 +166,3 @@, @@ -300,7 +301,7 @@, @@ -316,2 +317,2 @@); the disk pre-read truthed every coordinate byte-for-byte before the apply (the file untouched by steps 1-5, the counts-are-checksums law held) — no re-location needed.

THE ADJUSTMENT (mechanical only, the content verbatim — not one character changed): the dispatch rendering stripped the context lines' leading marker spaces — restored per the unified-diff law (one leading space each: hunk 1's four including the blank context at :3, hunk 2's two, hunk 4's two, hunk 5's two, hunk 6's five); the removed/added lines byte-identical to the dispatch.

THE READ-BACK (the file re-read, the disk the truth): (a) :1 and :4 the module docstring's "33-tool" twice; (b) :8 the Refuses' "33-op law"; (c) :66 _EXPECTED_TOOL_COUNT = 33 (the comment at :64-65 naming "find-peaks, bootstrap, and sobol"); (d) :121 the "sobol" usage-guidance entry (after bootstrap at :120, the closing brace at :122); (e) :167 "not 33 registrations"; (f) the census docstring's two 33s — :301 "(33 records, the 33-op" and :306 its Refuses' "the 33-op law"; (g) the RuntimeError's :317 "the 33-op law — Q-CALC-1's " and :318 "the find-peaks, bootstrap, and sobol inclusions)" — the three inclusions named; the file's total line count 360 — the expected 359 + 1, exact (EOL LF, 19711 bytes, +151).

THE FINDING RIDING THE APPLY (disclosed, not cured at this seat — zero decisions, the content never changes): ruff E501 at catalog.py:121 (132 > 120) — the design's own verbatim sobol guidance entry, one string literal over the 120 line-length law; a re-flow is a content change, outside this seat's powers — it rides to the design seat (the step-1 E501-at-engine.py:595 precedent, cured there by micro-step 2b). No ignores added (the zero-ignore law); nothing else touched.
## Reported by jikko — 2026-12-17T17:30:30Z

STEP 6b of 12 (the catalog E501 micro-cure) — the sobol guidance string re-flowed under the 120 law: APPLIED.

THE RECEIPT: patch apply on src/kepric_calculate/mcp/catalog.py — 1 hunk, applied cleanly at the stated coordinate (@@ -121 +121,2 @@), NO mechanical adjustment (the disk pre-read truthed :121 byte-for-byte — the 132-char guidance string exactly as the removed line carried it; the hunk carries no context lines, so no marker-space restoration needed; the content verbatim, not one character changed — the em-dash byte-identical, the implicit string concatenation exactly as the design wrote it).

THE READ-BACK (the file re-read, the disk the truth): :121 `    "sobol": "Zero entropy by construction — no seed; the deterministic space-filling fill, "` at 93 chars; :122 `    "kepric_shuffle for seeded permutation.",` at 45 chars — both under the 120 line-length law; the dict's closing brace now at :123; the file's total line count 361 — the expected 360 + 1, exact (EOL LF, 19718 bytes, +7: the two lines' 138 chars against the original line's 132, plus the one new LF).

THE RUFF RECEIPT (the instrument fired): `uv run ruff check .` → "All checks passed!" — E501 at catalog.py:121 DEAD, the receipt the dispatch named; zero findings across the tree.

Nothing else touched. The disclosed seam unchanged (test_mcp's census pin stays RED until step 9 truths it) — this step touches catalog.py's guidance string only.
## Reported by jikko — 2026-12-17T17:31:48Z

STEP 7 of 12 (the serve.py docstring counts at 33) — APPLIED.

THE RECEIPT: patch apply on src/kepric_calculate/mcp/serve.py — 2 hunks, applied cleanly at the stated coordinates (@@ -1,3 +1,3 @@, @@ -293,3 +293,3 @@); the disk pre-read truthed both hunks' context byte-for-byte before the apply (:1 and :3 the docstring pair at 32, :293-295 the comment trio at 32 — the file untouched by steps 1-6b) — no re-location, no header correction, first-try placement.

THE ADJUSTMENT (mechanical only, the content verbatim — not one character changed): the dispatch rendering stripped the context lines' leading marker spaces — restored per the unified-diff law (hunk 1's blank context line at :2, hunk 2's context line '# The bootstrap — U2 composed as discovery="direct"...' at :293); the removed/added lines byte-identical to the dispatch.

THE READ-BACK (the file re-read, the disk the truth): the docstring's "33 records" twice — :1 "the catalog's 33 records registered as OunceMCP tools over stdio." and :3 "the 33 catalog records registered as OunceMCP tools over stdio;"; the comment's :294 "the ruled 33-tool catalog behind search meta-tools;" and :295 "(the client sees all 33)."; the file's total line count 316 — the expected unchanged count (replacements only), exact (EOL LF, 18801 bytes, size unchanged — the 32→33 deltas same-width).

Nothing else touched. The disclosed seam unchanged (test_mcp's census pin stays RED until step 9 truths it — this step touches serve.py's prose only).
## Reported by jikko — 2026-12-17T17:32:53Z

STEP 8 of 12 (the __main__ docstring counts at 33) — APPLIED.

THE RECEIPT: patch apply on src/kepric_calculate/mcp/__main__.py — 1 hunk, applied cleanly at the stated coordinate (@@ -1,4 +1,4 @@), NO mechanical adjustment (the diff verbatim, first-try placement; the disk pre-read truthed the coordinate before the apply — lines 1-4 byte-identical to the hunk's old side, the file untouched by steps 1-7; the context lines' leading marker spaces carried in the dispatch's raw text — the blank context at :2 and 'serve.main.' at :4 — no restoration needed; content untouched, not one character changed).

THE READ-BACK (the file re-read, the disk the truth): "33 tools" TWICE — :1 '"""The -m entry — python -m kepric_calculate.mcp serves the 33 tools over stdio.' and :3 'Purpose: the -m entry — python -m kepric_calculate.mcp serves the 33 tools over stdio through'; the file's total line count 16 — the expected unchanged count, exact (EOL LF, 500 bytes). Nothing else touched.
## Reported by jikko — 2026-12-17T17:38:02Z

STEP 9 of 12 (the progressive placement protocol) — the test_mcp count truths at 33 (the census pin, the README marker, the stale-31 cured): APPLIED.

THE RECEIPT: patch apply on tests/test_mcp.py — 8 hunks, applied cleanly at the stated coordinates (@@ -6,4 +6,4 @@, @@ -29,2 +29,2 @@, @@ -32,2 +32,2 @@, @@ -73,2 +73,2 @@, @@ -659,5 +659,5 @@, @@ -687,4 +687,4 @@, @@ -693,2 +693,2 @@, @@ -696 +696 @@), zero findings riding the apply. The disk pre-read truthed every coordinate byte-for-byte BEFORE the apply (the file untouched by steps 1-8, the coordinates UNCHANGED exactly as the dispatch stated) — no re-location needed, first-try placement.

THE ADJUSTMENT (mechanical only, the content verbatim — not one character changed): the dispatch rendering stripped the context lines' leading marker spaces — restored per the unified-diff law, one leading space each, the disk's own bytes flush after the marker (flush at column zero for :7/:8/:30/:33/:74/:659 — the at-line at :8 flush exactly as the rendering note pinned; the four-space content indent for :662/:687/:689/:694). The removed/added lines byte-identical to the dispatch; hunk 8 carries no context lines, no restoration needed.

THE READ-BACK (the file re-read, the disk the truth): :6 "below: serve.py's import-time registration of the 33 catalog records under the"; :73 "# The registration fires HERE — serve.py's import-time registration of the 33 catalog" (the phrase's "records" on :74, the pinned pair); :9 "the census (list_tools' thirty-three definitions),"; the census test's docstring at :660 "list_tools' thirty-three definitions (the 33-op" with :661 "law; discovery='direct' the ruled client-visible shape).\"\"\"" — NOTE: the dispatch's read-back named :661 for the second "thirty-three definitions"; the disk truths it at :660 (the hunk's own -659,5 header pins the def at :659, the docstring's first line at :660 — the expectation's one-line slip, not the landing's; every content truth exact); the stale-31 cured at :29 "the 33 kepric_<op>"; the pin at :663 "assert len(tools) == 33"; the marker at :696 "marker = \"census-checked at 33:\""; the README-equality docstring's own truths at :688 (the 33 kepric_<op>), :690 ('census-checked at 33:'), :693 (the count's pin (33)); the file's total line count 702 — the expected unchanged count (replacements only), exact (EOL LF, 38843 bytes, +4 from the pre-read's 38839: the two thirty-two -> thirty-three growths at :9 and :660, each +2).

Nothing else touched. The disclosed interim red CURED at this step: the census pin and the README marker truth to 33, matching the live 33-op catalog (the step-4 seam's red gone).
## Reported by jikko — 2026-12-17T17:44:49Z

STEP 10 of 12 (the progressive placement protocol) — the KAT positives + refusal rows on tests/test_kat.py: APPLIED (a finding riding the apply disclosed at the tail).

THE RECEIPT: patch apply on tests/test_kat.py — 2 hunks, applied cleanly at the stated coordinates (@@ -286,5 +286,32 @@ hunk A the _SOBOL positives block; @@ -432,3 +459,19 @@ hunk B the sobol refusal rows); the disk pre-read truthed both pre-images byte-for-byte BEFORE the apply (:286-:290 and :432-:434; the file 900 lines, untouched by steps 1-9).

THE ADJUSTMENTS (mechanical only, the content byte-identical to the canonical — the counts-are-checksums law demanded each): (1) hunk A's third positive row (d=2 count=4) restored to its canonical 5-line dict — the dispatch's rendering had collapsed it to a single line (4 lines lost against the hunk's own +286,32 header and the dispatch's own arithmetic "943: 900 + 27 + 16"; the design's part-3 canonical bytes agree — the 27-line body); (2) hunk B's final line restored as trailing CONTEXT " ]" (the rendering showed it as an added "+]"; the header's 3-old count and the design's canonical pin it context); (3) the context lines' leading marker spaces restored (hunk A's "    )," leading line, hunk B's two leading lines — the standing rendering note). The count=1250001 pre-gate row applied as dispatched (the F2-cured canonical: 1,250,001 x 8 = 10,000,008 > 10,000,000).

THE READ-BACK (the file re-read, the disk the truth): the _SOBOL block's three positive rows — :296 the zero-vector {"result": [[0, 0]]}; :303 the d=1 eight-point walk [[0], [0.5], [0.75], [0.25], [0.375], [0.875], [0.625], [0.125]]; :311 the d=2 sample rows [[0, 0], [0.5, 0.5], [0.75, 0.25], [0.25, 0.75]]. The six refusal rows — :465 d=0 ("a dimension count from 1 through 8"); :467-:468 d=9 ("past the table's 8 dimensions", "the d-ceiling"); :470 d=1.5 ("the int contract"); :471 count=0 ("a non-positive point count"); :472 count=abc ("the int contract"); :474-:475 count=1250001 at d=8 ("past the compute-cost ceiling", "the smaller count or the fewer dimensions"). The file's total line count 943 — the expected 900 + 27 + 16, exact (EOL LF, 43888 bytes, +1935).

THE FINDING RIDING THE APPLY (disclosed, not cured at this seat — zero decisions, the content never changes): the four one-line refusal rows (:465, :470, :471, :472) ship WITHOUT their list separators — each row tuple ends ",))" with no trailing comma, so the adjacent rows parse as CALL expressions. The instrument's receipt: pyright 4 errors riding the apply — reportCallIssue "tuple is not callable" at :465:5 and :470:5 named, the list's reportAssignmentType among them; 0 warnings. The bytes are the canonical's OWN (byte-identical in the design's part 3 at sobol-design.md and in the step-10 dispatch — verified against both before the apply; the disk's existing one-liner rows all carry the separator, the sobol rows' omission a composition slip at the design seat). A separator is a content change — outside this seat's powers; it rides to the design seat for the micro-cure (the 2b/6b precedent). UNTIL CURED the file errors at import — the battery must not fire at the close on this state; steps 11-12's hunks land at coordinates this finding does not shift (pure insertions, textual applies unaffected). No ignores added (the zero-ignore law); nothing else touched.
## Reported by jikko — 2026-12-17T17:47:14Z

STEP 10b of 12 (the comma micro-cure) — the four one-line sobol refusal rows' trailing list separators restored: APPLIED.

THE RECEIPT: patch apply on tests/test_kat.py — 1 hunk, applied cleanly at the stated coordinate (@@ -465,13 +465,13 @@), NO mechanical adjustment (the diff verbatim, first-try placement; the disk pre-read truthed the four - lines byte-for-byte at :465/:470/:471/:472 and the context rows in place; this rendering carried the context lines' leading marker spaces — no restoration needed; the content changed ONLY by the four commas).

THE READ-BACK (the file re-read, the disk the truth): :465 `(("sobol", "--dimensions=0", "--count=4"), ("a dimension count from 1 through 8",)),`; :470 `(("sobol", "--dimensions=1.5", "--count=4"), ("the int contract",)),`; :471 `(("sobol", "--dimensions=2", "--count=0"), ("a non-positive point count",)),`; :472 `(("sobol", "--dimensions=2", "--count=abc"), ("the int contract",)),` — all four rows now end `,)),`; the file's total line count 943 — the expected unchanged count (comma-only; size 43888 -> 43892, +4 bytes, exactly the four commas).

THE PYRIGHT RECEIPT (the instrument fired): `uv run pyright` → 0 errors, 0 warnings, 0 informations — the "tuple is not callable" class DEAD, the file import-valid, the receipt the dispatch named. Nothing else touched.
## Reported by jikko — 2026-12-17T17:50:03Z

STEP 11 of 12 (the KAT's sobol driver + the two property tests) — APPLIED.

THE RECEIPT: patch apply on tests/test_kat.py — 2 hunks, applied cleanly at the stated coordinates (@@ -513,5 +513,11 @@, @@ -764,5 +770,28 @@), NO mechanical adjustment (the disk pre-read truthed both pre-images byte-for-byte — hunk C's at :513-517, hunk D's at :764-768, step 10's +43 shift exact; the served dispatch carried the context marker spaces intact — no restoration needed; the diff verbatim, first-try placement, content untouched). The patch's own checks: zero findings.

THE READ-BACK (the file re-read, the disk the truth): def test_the_sobol_positives at :517 — the parametrized driver over _SOBOL (the decorator at :516; the constant landed by step 10 at :293 with its three rows — the zero-vector first point, the d=1 walk, the d=2 sample); def test_sobol_determinism_no_seed_axis at :773 (the zero-entropy identical re-run proof); def test_sobol_first_power_of_two_coordinates_distinct at :784 (the first-2^m dyadic partition pinned in-form); the file's total line count 972 — the expected 943 + 6 + 23, exact (EOL LF, 45292 bytes).

Nothing else touched.
## Reported by jikko — 2026-12-17T17:55:06Z

STEP 12 of 12 (the CLOSE — the battery + the floors fired, NO patch this step, the verification act): GREEN — the placement complete.

THE BATTERY'S RECEIPT: the test instrument's all-run → "165 passed in 6.51s" — the expected count EXACT: 154 + the 11 sobol rows (3 positives + 6 refusals + 2 properties), zero failures, zero skips, zero errors.

THE FLOOR RECEIPTS: `uv run ruff check .` → "All checks passed!" (zero findings across the tree); `uv run pyright` → "0 errors, 0 warnings, 0 informations" (zero findings). The zero-findings bar held at the close — the sequence's disclosed transients all dead, each cured at its own step: E501 at engine.py:595 (cured 2b), E501 at catalog.py:121 (cured 6b), the unused-function seam (cured at step 4's registration), the four missing list separators (cured 10b).

THE TWELVE STEPS' LANDING SUMMARY (each step's receipt + any adjustment, from this seat's own prior reports):

- STEP 1 (the direction-table + pre-gate + helper insertion): APPLIED — 1 hunk clean @@ -542,14 +542,114 @@, NO adjustment; _SOBOL_TABLE :557 (8 Bratley-Fox tuples), _SOBOL_MAXCOL = 30 :567, _gate_sobol :572, _sobol_directions :608 (the degree-0 branch :636); engine.py 1916 lines.
- STEP 2 (the _cmd_sobol handler): APPLIED — 1 hunk clean @@ -1679,4 +1679,98 @@, NO adjustment; the five-field docstring (THE METHOD FIXED named), the doors (dimensions < 1, > 8, count <= 0, the pre-gate), the Gray-code dyadic emission; 2010 lines.
- STEP 2b (the E501 micro-cure at engine.py:595): APPLIED — 1 hunk @@ -594,4 +594,5 @@; ADJUSTMENT: the rendering-stripped context marker spaces prepended (mechanical only); :595-:596 each under the 120 law; 2011 lines; ruff "All checks passed!" — E501 dead.
- STEP 3 (the module-head truths): APPLIED — 3 hunks clean; ADJUSTMENTS: marker spaces restored, hunk 2's drifted line restored as REMOVED per its own counts (old 7 -> new 9), hunk 3's header new-count corrected +79,12 -> +79,11 (the counts-are-checksums law); the RULED SHAPE 33 at :21-24, the REFUSALS domains grown :65-73, the PROVENANCE whole :79-89 ("sobol LANDED third", "30 -> 31 -> 32 -> 33 here"); 2016 lines (the dispatch's expected 2014 its own arithmetic slip — its hunks net +5).
- STEP 4 (the parser description 33 + the registration live): APPLIED — 2 hunks; ADJUSTMENT: both headers re-located +1 (the disk pre-read truthed the drift — @@ -1783,10 +1783,10 @@, @@ -1940,3 +1940,7 @@); the description at 33 (:1786, :1790); the registration live :1942-1945; 2020 lines; the pyright unused-_cmd_sobol transient CURED here (the reference landed).
- STEP 5 (the README census line at 33): APPLIED — 1 hunk @@ -82 +82 @@, NO adjustment; the three deltas — "All 33 ops", "census-checked at 33:", `kepric_sobol` appended after `kepric_bootstrap`; 152 lines unchanged.
- STEP 6 (the catalog riders at 33): APPLIED — 7 hunks clean; ADJUSTMENT: marker spaces restored; the docstring's "33-tool" twice, the "33-op law", _EXPECTED_TOOL_COUNT = 33 (:66), the sobol usage-guidance entry (:121), "not 33 registrations" (:167), the census docstring + RuntimeError texts naming all three inclusions; 360 lines.
- STEP 6b (the catalog E501 micro-cure at :121): APPLIED — 1 hunk @@ -121 +121,2 @@, NO adjustment; the guidance string re-flowed to :121-:122 (implicit concatenation, the content byte-identical); 361 lines; ruff "All checks passed!" — E501 dead.
- STEP 7 (the serve.py docstring counts at 33): APPLIED — 2 hunks clean (@@ -1,3 +1,3 @@, @@ -293,3 +293,3 @@); ADJUSTMENT: marker spaces restored; "33 records" twice (:1, :3), the comment trio (:294-:295, "the client sees all 33"); 316 lines unchanged.
- STEP 8 (the __main__ docstring counts at 33): APPLIED — 1 hunk @@ -1,4 +1,4 @@, NO adjustment; "33 tools" twice (:1, :3); 16 lines unchanged.
- STEP 9 (the test_mcp count truths at 33): APPLIED — 8 hunks clean; ADJUSTMENT: marker spaces restored (the flush-at-column-zero at-lines honored); "33 catalog records" (:6, :73), "thirty-three definitions" (:9, :660), the stale-31 cured (:29), the pin `assert len(tools) == 33` (:663), the marker "census-checked at 33:" (:696); 702 lines unchanged; the step-4 disclosed interim red CURED here (the census pin + README marker match the live 33-op catalog).
- STEP 10 (the KAT positives + refusal rows): APPLIED — 2 hunks (@@ -286,5 +286,32 @@, @@ -432,3 +459,19 @@); ADJUSTMENTS: hunk A's collapsed third row restored to its canonical 5-line dict (the rendering had lost 4 lines against the hunk's own +32 header), hunk B's final line restored as trailing context, marker spaces; the _SOBOL block :293-:314 and the six refusal rows :465-:475 landed; 943 lines. DISCLOSED riding: the four one-line rows' missing trailing list separators — pyright 4 errors, the import blocker — rode to the design seat (never hand-fixed at this seat).
- STEP 10b (the comma micro-cure): APPLIED — 1 hunk @@ -465,13 +465,13 @@, NO adjustment; the four rows now end `,)),` (:465, :470, :471, :472); 943 lines unchanged (+4 bytes, exactly the commas); pyright "0 errors, 0 warnings, 0 informations" — the "tuple is not callable" class dead, the file import-valid.
- STEP 11 (the KAT's sobol driver + the two property tests): APPLIED — 2 hunks clean (@@ -513,5 +513,11 @@, @@ -764,5 +770,28 @@), NO adjustment; test_the_sobol_positives :517 (the parametrized driver over _SOBOL), test_sobol_determinism_no_seed_axis :773 (the zero-entropy identical re-run), test_sobol_first_power_of_two_coordinates_distinct :784 (the first-2^m dyadic partition); 972 lines.
- STEP 12 (this close): the battery 165/165, ruff + pyright at zero — the verification act done, no patch this step.

THE CLOSE'S READ-BACK (the whole-design read, the disk the truth, fresh at the close):

- THE ENGINE AT 33 OPS: engine.py :21-24 — "THE RULED SHAPE — 33 deterministic ops (Q-CALC-1's six arithmetic and counting + Q-CALC-EXPANSION's 24: statistics, combinatorics, distribution, seeded permutation + the 0.4.0 inclusions' find-peaks, bootstrap, and sobol), each a PURE QUERY"; the registration live at :1942-1945 — add_parser("sobol", ...) + the --dimensions flag (:1943) + the --count flag (:1944) + set_defaults(handler=_cmd_sobol) (:1945), sitting between bootstrap's set_defaults (:1941) and return parser (:1946); the file 2020 lines (92589 bytes).
- THE CENSUS SURFACES TRUTHED AT 33: README.md :82 ("All 33 ops ship as tools", "census-checked at 33:", `kepric_sobol` appended in the enumeration's own style); catalog.py (the 33-tool docstring, _EXPECTED_TOOL_COUNT = 33 at :66, the sobol usage-guidance entry at :121-:122, the census RuntimeError naming the find-peaks, bootstrap, and sobol inclusions); serve.py (:1, :3) + __main__.py (:1, :3) docstrings at 33; test_mcp.py's pin (:663) + marker (:696) — the battery's census row and README-equality row among the 165 green, the doc == disk law held.
- THE KAT GROWN: tests/test_kat.py 972 lines — the _SOBOL block :293-:314 (the zero-vector first point [[0, 0]] pinned, the d=1 eight-point walk [[0], [0.5], [0.75], [0.25], [0.375], [0.875], [0.625], [0.125]], the d=2 sample rows); the six refusal rows :465-:475 (d=0, d=9 past the table's d-ceiling, d=1.5 the int contract, count=0 non-positive, count=abc the int contract, count=1250001 at d=8 the pre-gate); the parametrized driver :517; the two properties :773 (the no-seed-axis identical re-run) and :784 (the first 2^3 coordinates the distinct dyadic partition k/8, k = 0..7).
- EVERY STEP'S LANDING NAMED above — twelve steps, fifteen report events (the micro-cures 2b, 6b, 10b at their positions), zero patch refusals across the sequence, every adjustment mechanical-only and disclosed at its step, no ignores added anywhere (the zero-ignore law held).

THE PLACEMENT COMPLETE: the engine's 33rd op live — the zero-entropy deterministic Sobol sequence (no seed, no scramble, the index the only driver), the classic Bratley-Fox direction-number table as data at the ruled d <= 8 ceiling, exact dyadic float bytes (x/2^30, exact in binary floating point by construction), the engine's first value-GENERATING op; the battery green at the grown count (165), both floors at zero. The twelve-step progressive placement closed whole.
