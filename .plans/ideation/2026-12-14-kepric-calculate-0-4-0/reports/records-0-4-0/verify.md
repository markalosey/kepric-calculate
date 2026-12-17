<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — records-0-4-0/verify

**Route:** kepric-calculate-0-4-0 (executing) | **Events:** 4 | **Reports:** 2

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-17T18:17:53Z |
| 2 | report | kensho | 2026-12-17T18:28:15Z |
| 3 | dispatch | shinko | 2026-12-17T18:42:46Z |
| 4 | report | kensho | 2026-12-17T18:43:24Z |
## Reported by kensho — 2026-12-17T18:28:15Z

THE RECORDS STAGE'S VERIFY — the bumped tree verified whole. VERDICT: GREEN — the records-0-4-0-gate's first three conditions verified; no findings within scope; one out-of-scope observation named at the tail for the routing (the kiroku-migration window's residue).

1. THE SUITE REFIRED (the battery whole + the floors, receipts verbatim):
- uv run pytest: "165 passed in 10.36s" — 165/165, the expected count exact.
- uv run ruff check .: "All checks passed!" — zero findings.
- uv run pyright: "0 errors, 0 warnings, 0 informations" — the 0/0/0 bar, the literal pass string.
- The KAT re-fired standalone (the version row's own file): tests/test_kat.py -> "142 passed in 7.54s".
- No row pins the version literal: the battery read whole (test_kat.py 972 lines, test_error_lane.py 161, test_mcp.py 702) — zero version-literal pins in any row; the --version row (test_kat.py:923-932) reads the single source in-process (from kepric_calculate import __version__, :85) — the row VERSION-INDEPENDENT by construction.

2. THE VERSION'S SINGLE SOURCE:
- engine.py:118 `__version__ = "0.4.0"` — read verbatim (the single-source comment :114-117).
- __init__.py:13 `from .engine import __version__, main` — the re-export READS the single source; no second literal; the file untouched by the bump (mtime 2026-12-15, predating the sitting's patch).
- THE LITERAL ONCE IN src/ — the full census, every file read whole (engine.py 2020 lines, __init__.py 15, __main__.py 15, mcp/__init__.py 9, mcp/serve.py 316, mcp/catalog.py 361, py.typed the 1-line PEP 561 marker): exactly ONE version literal (engine.py:118); every other "0.4.0" string is the inclusions-ruling's NAME in provenance prose (engine.py :23, :79, :1514, :1558, :1600, :1714, :1789; catalog.py :65) — never a version pin; no second __version__ assignment anywhere in src/.
- THE --VERSION FIRED LIVE — the receipt verbatim: "kepric-calculate 0.4.0". The KAT's row test_the_version_flag (test_kat.py:923-932) fires [sys.executable, -m kepric_calculate, --version] and byte-asserts stdout == f"kepric-calculate {__version__}\n" — the row PASSED in both the 165-battery and the 142-row standalone re-fire: exit 0, stdout "kepric-calculate 0.4.0\n" (the single source at :118), stderr byte-empty. The dispatch's expected form exact.
- Line-reference note (cosmetic, named never a finding): the gate record's and the KAT comment's "engine.py:102" (test_kat.py:82) are the pre-inclusions historical positions — the inclusions' docstring growth (+16 lines) moved the literal to :118; the disk the truth; the row's version-independence unaffected (it imports the symbol, never the line).

3. THE RIDERS' READ:
- pyproject.toml:26 `version = "0.4.0"` — read verbatim.
- ci.yml:132 `run: pip install "dist/kepric_calculate-0.4.0-py3-none-any.whl"` — the bare wheel, the exact filename never a glob.
- release.yml:82 `run: python3 -m pip install "dist/kepric_calculate-0.4.0-py3-none-any.whl[mcp]" pytest ruff pyright` — the mcp-extra wheel.
- THE STALE GREP "0.3.0" ZERO across pyproject + the workflows + src/ — all four surfaces read whole (pyproject.toml 164 lines; ci.yml 170; release.yml 105; src/ seven files): ZERO hits (pyproject:105's `<0.3` is kepric-kiroku's bounded range pin, never the stale literal).
- THE README TRUTHED AT 33 — :12 "**33 operations**, all with the same receipt-carrying output:"; :19 the inclusions bullet (find-peaks the indices list, bootstrap the seeded percentile CI, sobol the zero-entropy points); :20 "the same 33 operations as MCP tools"; :83 the census line "All 33 ops ship as tools ... census-checked at 33:" carrying the 33 kepric_ names — the dispatch's ":82" is the pre-patch position: the inserted inclusions bullet at :19 shifted it to disk :83 (the same drift class the version-bump report named at :20-vs-:19; the disk the truth; the row's pin is marker-based — "exactly one line carries it" — line-number-independent); :117 "- **33 ops** — arithmetic and counting, statistics, combinatorics, distribution, seeded permutation, the 0.4.0 inclusions (find-peaks, bootstrap, sobol):"; the ops table :121-:153 = EXACTLY 33 rows, the three inclusions rows at :151-:153. EVERY COUNT CLAIM 33 — verified LIVE, not only read: test_readme_tool_names_equal_catalog PASSED (the census-marker line's names set-equal the live catalog's 33 tool_names — doc == disk) and test_list_tools_census PASSED (len(tools) == 33).
- THE AGENTS.md CENSUS — the disk file is 4 lines (the generated header, the regen comment, a blank, the purpose line): ZERO count claims — no op counts, no test counts, no pack-routing table at the root file -> no regen needed this stage; the census the evidence, per the dispatch's ruling.
- THE UV.LOCK — the collaborator's hand item, ITS RECEIPT PRICED: uv.lock:692-693 `name = "kepric-calculate"` / `version = "0.4.0"` (source = { editable = "." }) — the re-resolution HAS LANDED (the lock's mtime two seconds after the bump files — the collaborator's hand fired at the bump window): the lock carries 0.4.0, the hand item done before the tag, per the gate's law.
- THE ZERO-IGNORES BAR (the gate's condition 3's tail) — the configs carry no ignore keys ([tool.ruff.lint] select-only at pyproject:144-148; [tool.pyright] strict + include at :124-135); the code census (src/ + tests/ read whole) shows zero noqa / type: ignore directives; ruff + pyright green whole-tree (the receipts above).

THE VERIFY VERDICT: GREEN — the battery 165/165, the floors at zero findings, the version's single source fired live ("kepric-calculate 0.4.0"), the riders fresh at every pinned site, the lock's receipt priced. The land sequences behind this green.

ONE OUT-OF-SCOPE OBSERVATION (named for the routing — the kiroku-migration window's residue, never a records-stage finding; its acts landed at this tree today): pyproject.toml:39 `requires-python = ">=3.12"` (comment :33-38: "the matrix {3.12-3.14}, re-baselined 2026-12-17 at the kiroku-migration window (the collaborator's ruling 'move it up to 3.12' ... the 3.11 split retired)"; classifiers :50-52 = 3.12/3.13/3.14 only) — while ci.yml:52 still carries the matrix ["3.11", "3.12", "3.13", "3.14"] (header comment :22 names the {3.11-3.14} shape) and README :6 "works on Python 3.11+" + :114 "Python >= 3.11 ... the tested matrix: 3.11, 3.12, 3.13, 3.14". The CI's 3.11 leg would REFUSE the editable install at the push (pip enforcing Requires-Python >=3.12 on 3.11) — the matrix leg and the README's floor prose are the migration's open residue; they need the migration's cure (or a ruling) before the land's push, or the CI reds at that leg. Named because the land sequences behind this green; the routing the coordinator's.
## Reported by kensho — 2026-12-17T18:43:24Z

RECORDS STAGE, VERIFY RE-FIRE — the final tree's instruments fired, the three receipts verbatim. VERDICT: GREEN.

1. THE BATTERY (uv run pytest): "165 passed in 10.56s" — 165/165, the expected count exact.
2. RUFF (uv run ruff check .): "All checks passed!" — zero findings.
3. PYRIGHT (uv run pyright): "0 errors, 0 warnings, 0 informations" — the 0/0/0 bar, the literal pass string.

THE RE-VERIFY VERDICT: GREEN — the battery 165/165, both floors at zero findings; the residue cure's edits (catalog.py's docstring scoping notes among them) carry the tree clean; no findings within scope. The land sequences behind this green.
