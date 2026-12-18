<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — records-0-5-0/version-bump

**Route:** kepric-calculate-0-5-0 (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-18T04:56:24Z |
| 2 | report | jikko | 2026-12-18T05:04:21Z |
## Reported by jikko — 2026-12-18T05:04:21Z

APPLIED — the version bump landed in one patch, four file sections, the literal truthed 0.4.0 -> 0.5.0 at every disk site; zero decisions taken.

ADJUSTMENT (one minor correction of patching; the content never changed): the verbatim diff REFUSED at its first pass — the ci.yml and release.yml hunks' pre-images carried ten leading spaces on the `run:` lines; the disk truth is eight (the dispatch's rendering artifact). The strict-semantics refusal reversed the whole transaction (no partial landing); both files were re-read raw, the two pre-images trued to the disk's eight spaces, and the re-applied patch landed all four sections cleanly (the engine.py:127 and pyproject.toml:26 sections applied verbatim as dispatched).

THE READ-BACK — the four 0.5.0 truths (raw bytes on disk):
- src/kepric_calculate/engine.py:127 __version__ = "0.5.0"
- pyproject.toml:26 version = "0.5.0"
- .github/workflows/ci.yml:132 run: pip install "dist/kepric_calculate-0.5.0-py3-none-any.whl"
- .github/workflows/release.yml:82 run: python3 -m pip install "dist/kepric_calculate-0.5.0-py3-none-any.whl[mcp]" pytest ruff pyright

THE KEPT-CLASS GREP — "0.4.0" across src/ + pyproject.toml + the two workflows returns ONLY the fourteen kept provenance-prose sites (the 0.4.0 arc's history, named, never truthed):
- engine.py's nine: 23 and 82 (module docstring — THE RULED SHAPE, INCLUSIONS PROVENANCE), 599 (_gate_sobol), 1523 (_cmd_find_peaks), 1567 (_quantile_at), 1609 (_cmd_bootstrap), 1723 (_cmd_sobol), 1837 (_cmd_cubic_spline), 1974 (the _build_parser argparse description — the one code-lane site, found by the full raw read; the content index cannot see it);
- test_kat.py's two: 269, 289 (the inclusion comment blocks);
- catalog.py's one: 65 (the 34-op law comment);
- README's two: 19, 118.
pyproject.toml, ci.yml, release.yml carry zero remaining 0.4.0 — the grep clean. (The tree-wide phrase census confirms no other working-tree site; the rest of its hits are .plans record-home history, out of scope.)

NOT DONE by design: uv.lock's own entry regenerates at the collaborator's `uv lock` re-run (the cycle-generated law) — never a hand edit.
