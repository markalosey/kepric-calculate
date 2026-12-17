<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — records-0-4-0/version-bump

**Route:** kepric-calculate-0-4-0 (executing) | **Events:** 6 | **Reports:** 3

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-17T18:11:33Z |
| 2 | report | jikko | 2026-12-17T18:14:33Z |
| 3 | dispatch | shinko | 2026-12-17T18:14:59Z |
| 4 | report | jikko | 2026-12-17T18:17:33Z |
| 5 | dispatch | shinko | 2026-12-17T18:36:27Z |
| 6 | report | jikko | 2026-12-17T18:42:16Z |
## Reported by jikko — 2026-12-17T18:14:33Z

APPLIED — records stage, step 1 of 2: the version literal truthed 0.3.0 -> 0.4.0 at every disk site. One patch, four file sections, five hunks: src/kepric_calculate/engine.py (1), pyproject.toml (1), .github/workflows/ci.yml (2), .github/workflows/release.yml (1).

ADJUSTMENT (one, whitespace-only — the content never changed): the dispatch's inline pre-image carried 10 leading spaces on the two `run:` lines; the files' true bytes carry 8. The first apply REFUSED mid-apply at ci.yml:132 (strict pre-image; transaction REVERSED, nothing landed). Re-read the sites, re-issued with the files' true indentation — clean apply. The ci.yml:16 context line's stripped leading marker space restored per the standing rendering note.

READ-BACK (raw bytes, the five truths): engine.py:118 `__version__ = "0.4.0"`; pyproject.toml:26 `version = "0.4.0"`; ci.yml:132 `run: pip install "dist/kepric_calculate-0.4.0-py3-none-any.whl"`; release.yml:82 `run: python3 -m pip install "dist/kepric_calculate-0.4.0-py3-none-any.whl[mcp]" pytest ruff pyright`; ci.yml:15 the 33-name comment (`#   the two test pins (tests/test_mcp.py — the README's 33-name line held`).

GREP "0.3.0" across src/ + pyproject.toml + the two workflow files: ZERO hits (locate over the fresh post-patch index, divergences 0; all 151 tree-wide phrase hits are .plans/ records — historical, outside the four surfaces).

Not done (not mine): no lint/typecheck/test run — the coordinator runs the instruments; kensho is the second eyes. No other file touched.
## Reported by jikko — 2026-12-17T18:17:33Z

APPLIED — records stage, step 2 of 2: the README truthed at 33. One patch, one file section, four hunks on README.md (:12 the count prose, :18-:20 the bullet block, :116->:117 the ops prose, :149-:153 the table tail).

ADJUSTMENT (rendering-only, the content never changed): the dispatch's inline rendering had stripped the leading context-marker spaces on five context lines (the deterministic-utilities bullet, the blank line in hunk 2, the derive-seed row, the blank line and the trace-line-contract line in hunk 4) — restored per the standing rendering note. The compact single-line hunk headers (@@ -12 +12 @@, @@ -116 +117 @@) were accepted verbatim. Clean first apply — no refusal, no re-issue; pre-image confirmed by raw read before apply (lines 12, 18-20, 116, 149-151 byte-exact).

READ-BACK (raw bytes, post-patch): :12 "**33 operations**, all with the same receipt-carrying output:"; :18 the deterministic-utilities bullet, :19 the inclusions bullet directly after it ("- **The 0.4.0 inclusions**: find-peaks (the interior local maxima — the indices list), bootstrap (the seeded percentile CI of a carried statistic), sobol (the deterministic low-discrepancy points — zero entropy, no seed)"); :20 "the same 33 operations" ("- **For AI agents**: the same 33 operations as MCP tools (`pip install kepric-calculate[mcp]`)") — NOTE: the phrase sits at :20, not :19 (:19 is the inclusions bullet; the disk is the truth); :117 "- **33 ops** — arithmetic and counting, statistics, combinatorics, distribution, seeded permutation, the 0.4.0 inclusions (find-peaks, bootstrap, sobol):" (the header's +117 exact); :150 the derive-seed row, then the three rows :151-153 (find-peaks, bootstrap, sobol); total line count 156 (152 + 1 bullet + 3 rows, as expected); EOL LF.

Not done (not mine): no lint/typecheck/test run — the coordinator runs the instruments; kensho is the second eyes. No other file touched.
## Reported by jikko — 2026-12-17T18:42:16Z

APPLIED — records stage, step 3 (the absorbed residue): the floor truthed to 3.12 at every 3.11 claim. One patch, four file sections, seven line changes: .github/workflows/ci.yml (the :22 matrix comment, the :52 python-version matrix), .github/workflows/release.yml (the :64 range comment), README.md (the :6 prose claim, the :114 bound claim), src/kepric_calculate/mcp/catalog.py (the :13 and :210 scoping notes).

ADJUSTMENT: none — the dispatch's inline pre-image was byte-exact at all seven sites (raw pre-reads: ci.yml:22 column 0, ci.yml:52 8 spaces, release.yml:64 10 spaces, README :6/:114 column 0, catalog.py:13 column 0, catalog.py:210 4 spaces); the hunks carried no context lines (compact single-line headers), so no marker-space restoration was needed; clean first apply, no refusal, no re-issue.

READ-BACK (the grep): the tree-wide "3.11" phrase grep (locate, the fresh post-patch index, divergences 0) EXCLUDING .plans/ and docs-in/ returns ZERO — 121 hits total, every one under .plans/ (116: the historical records — packets.jsonl, junro.json, reports/, evidence/, this step's own dispatch event among them) or docs-in/ (5: the sobol prior-art intake tables, QUARANTINE — untrusted intake, never directive); zero hits on any code surface. Post-patch raw confirms all seven sites: ci.yml:22 "{3.12, 3.13, 3.14}", ci.yml:52 '["3.12", "3.13", "3.14"]', release.yml:64 "{3.12-3.14}", README:6 "works on Python 3.12+", README:114 "Python >= 3.12 ... the tested matrix: 3.12, 3.13, 3.14", catalog.py:13 and :210 "{3.12-3.14}"; line counts unchanged (ci.yml 170, release.yml 105, README.md 156, catalog.py 361).

THE NEAR-FORMS (named, never floor claims, out of scope; none carries the literal and none appears in the hit list): pyproject.toml:142 'target-version = "py311"' (ruff's lint-config target); ci.yml:71's comment ("the ruled select set, py311"); engine.py:1428 and :1573 the S311 rule ids (the shuffle seam precedent, the bootstrap seam).

TWO OBSERVATIONS (facts for the coordinator, no action taken — not mine to decide): (1) the dispatch's prose says "the nine literal claims cured"; the seven removed lines carry eight literal "3.11" occurrences (README:114 carries two) — the zero-hit grep holds either way. (2) pyproject.toml:12 still declares 'requires-python = ">=3.8"' (the founding floor-3.8 law, a different directive, untouched by this patch) — now standing beside README's "Python 3.12+" claim; whether the re-baseline reaches it is the coordinator's call.

Not done (not mine): no lint/typecheck/test run — the coordinator runs the instruments; kensho is the second eyes. No other file touched.
