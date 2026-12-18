<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — records-0-5-0/verify

**Route:** kepric-calculate-0-5-0 (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-18T05:05:10Z |
| 2 | report | kensho | 2026-12-18T05:11:48Z |
## Reported by kensho — 2026-12-18T05:11:48Z

THE RECORDS STAGE'S VERIFY — kensho, at the bumped tree (packet records-0-5-0/verify; the dispatch read first, the three steps fired in order).

§1 THE SUITE REFIRE — the receipts verbatim, the instruments' own words:
- the battery whole (pytest): "181 passed in 11.48s" — the expected 181, zero failures, zero skips. No row pins the version literal: the KAT's --version row derives its expectation from the module in-process (§2c), and a stale-pinned row could not ride a green battery at the bumped tree — the 181 itself the proof.
- ruff (make lint): "All checks passed!"
- pyright (make typecheck): "0 errors, 0 warnings, 0 informations"
The floors held: zero errors AND zero warnings.

§2 THE VERSION'S SINGLE SOURCE:
(a) engine.py:127 read verbatim (the raw bytes):
    127: __version__ = "0.5.0"
    under the comment (123-126): "The version's single source (engine-patch/version-flag, the sitting's sixth increment, 2026-11-29): the literal lives ONCE here — the __init__ re-export and the --version flag both read it (the import direction the same as main's — no cycle); the bump rides the records stage."
(b) THE LITERAL ONCE IN SRC/ — my own full-read census, every src/ file read whole:
    - engine.py (2221 lines, eight raw slices, no gaps): the quoted literal "0.5.0" appears exactly ONCE, at line 127. The --version flag reads it (engine.py:1985: parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")).
    - __init__.py (15 lines whole): line 13 "from .engine import __version__, main" — the re-export READS the single source, never a second literal; line 15 __all__ = ["__version__", "main"].
    - __main__.py (15 lines whole): imports main from the engine; no version bytes.
    - mcp/__init__.py (9 lines whole): declarative docstring only.
    - mcp/catalog.py (365 lines whole): the 34-op law comment (64-66) carries "0.4.0" (line 65) and "0.5.0" (line 66) as PROSE; no literal anywhere.
    - mcp/serve.py (316 lines whole): no version bytes at all.
    Every other "0.5.0" byte in the working tree is provenance prose (engine.py 24, 93, 1835, 1975 — the deepening's ruling history; README.md 20, 118; tests/test_kat.py 316), never a literal.
(c) THE --VERSION RECEIPT — the KAT's version row, green in the battery at the bumped tree (tests/test_kat.py:1009-1018, raw bytes verbatim):
    def test_the_version_flag() -> None:
        """The version flag — the single source's print: exit 0, the "prog version"
        line on stdout (the module's __version__ read in-process, NEVER the literal —
        the row VERSION-INDEPENDENT, the bump the records stage's act), stderr
        byte-empty (SystemExit(0) a BaseException, passing the widened try's
        except Exception uncaught)."""
        proc = _fire("--version")
        assert proc.returncode == 0, (proc.stdout, proc.stderr)
        assert proc.stdout == f"kepric-calculate {__version__}\n".encode(), proc.stdout
        assert proc.stderr == b"", proc.stderr
    _fire is the S603 fixed-argv subprocess lane (test_kat.py:93: subprocess.run([sys.executable, "-m", "kepric_calculate", *argv], ...)) — the wrapper's op-enum staleness the named standing class (FR-MEM-0488, named at the KAT's own module docstring), the subprocess lane the proof. The expectation's __version__ is imported at test_kat.py:85 ("from kepric_calculate import __version__") — the re-export read in-process; the row rode the 181 green = the single source fired live at 0.5.0 through [sys.executable, -m kepric_calculate, --version].
(d) NAMED, never truthed (the standing stale-pointer class, no finding against the bump): test_kat.py:82's comment cites "engine.py:102" — the literal's pre-growth address; the bytes live at engine.py:127 now (the 0.4.0 inclusions and the 0.5.0 deepening grew the module docstring above it; the pointer's "__init__:13" half still true). The mcp layer's engine.py:NNNN prose pointers (catalog.py's :1334/:1353-1480; serve.py's :114-126/:1548-1558/:1565-1566 and kin) drift the same way — the engine's growth moved the code under the pointers; the runtime unaffected (the catalog walks the live parser by introspection; the battery green).

§3 THE RIDERS' READ:
(a) pyproject.toml:26 verbatim: version = "0.5.0" (name = "kepric-calculate" at :25).
(b) .github/workflows/ci.yml:132 verbatim: run: pip install "dist/kepric_calculate-0.5.0-py3-none-any.whl" (the no-extra job — the exact filename, never a glob).
(c) .github/workflows/release.yml:82 verbatim: run: python3 -m pip install "dist/kepric_calculate-0.5.0-py3-none-any.whl[mcp]" pytest ruff pyright (test-the-wheel — the suite's-tools law held).
(d) THE STALE GREP "0.4.0" — returns ONLY the fourteen kept provenance-prose sites, every one confirmed at my own raw reads (named, never truthed — the arc's history):
    - engine.py's nine: 23 and 82 (the module docstring — THE RULED SHAPE, INCLUSIONS PROVENANCE), 599 (_gate_sobol), 1523 (_cmd_find_peaks), 1567 (_quantile_at), 1609 (_cmd_bootstrap), 1723 (_cmd_sobol), 1837 (_cmd_cubic_spline), 1974 (the _build_parser argparse description — the one code-lane site, invisible to the content index, confirmed in the raw bytes);
    - tests/test_kat.py's two: 269, 289 (the inclusion comment blocks);
    - src/kepric_calculate/mcp/catalog.py's one: 65 (the 34-op law comment);
    - README.md's two: 19, 118.
(e) THE GREP CLEAN beyond the fourteen: pyproject.toml (164 lines whole), ci.yml (170 whole), release.yml (105 whole) carry ZERO 0.4.0; serve.py, mcp/__init__.py, __init__.py, __main__.py (all whole) zero; README.md (158 whole) exactly 19 and 118; test_kat.py's complete doc census (112/112 docs served) carries the literal only at 269/289; tests/test_error_lane.py and tests/test_mcp.py carry none. jikko's fourteen confirmed in full — the count exact, the enumeration mine.
(f) uv.lock — NAMED as the collaborator's hand item: its kepric-calculate entry regenerates at the collaborator's `uv lock` at the shell (the cycle-generated law — never a hand edit); its receipt priced at the walk's close, never this verify's lane.

THE VERIFY VERDICT: GREEN. The suite refired whole at the bumped tree (181 + both floors); the version's single source truthed at every disk site — the literal ONCE in src/ at engine.py:127, the re-export and the --version flag both reading it, the KAT's version row green through the subprocess lane at 0.5.0; the riders all pinned at 0.5.0; the stale grep exactly the fourteen kept provenance-prose sites and nothing else. The land sequences behind this green.
