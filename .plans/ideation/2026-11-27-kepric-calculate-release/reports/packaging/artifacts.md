<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — packaging/artifacts

**Route:** kepric-calculate-release (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-11-28T17:37:50Z |
| 2 | report | kensho | 2026-11-28T17:40:20Z |
## Reported by kensho — 2026-11-28T17:40:20Z

packaging/artifacts REPORT (kensho, 2026-11-28 — READ-ONLY; instruments: read/glob/grep): (1) THE ARTIFACTS EXIST — VERIFIED: dist/ carries exactly kepric_calculate-0.1.0-py3-none-any.whl + kepric_calculate-0.1.0.tar.gz (both expected filenames, byte-exact) + dist/.gitignore (one line '*' — dist self-ignoring from git; the standard uv-build artifact, never a distribution). (2) THE WHEEL'S CONTENTS — NOT LISTED, THE INSTRUMENT LIMIT NAMED HONESTLY: the read instrument refuses binary on both archives verbatim ('Cannot read binary file'); grep blind to binary (even the plain-bytes strings a zip's central directory stores return nothing); no zip/tar/shell listing channel at this seat (the no-shell law). PRICED IN LIEU: the pyproject's wheel target (packages = [src/kepric_calculate]; the exclusions; the tests never named) + the build inputs on disk (src/kepric_calculate/ = __init__.py, engine.py, __main__.py, py.typed, mcp/{__init__.py, catalog.py, serve.py, __main__.py} — the four modules); the METADATA/entry_points/mcp-extra interiors UNVERIFIED at this seat. (3) THE SDIST'S CONTENTS — same limit, doubly so (the gzip opacity beneath the binary blindness): NOT LISTED; priced on the pyproject's sdist target (the include list src/tests/README.md/LICENSE; the ruled exclusions) + the inputs on disk (tests/ = test_kat.py + test_mcp.py exactly; README.md + LICENSE at root, both found). (4) THE COURTESY LAW — the promise readable (the wheel target names only the package; the sdist include names tests); the artifacts' practice UNVERIFIED at this seat. VERDICTS, STRAIGHT: existence VERIFIED; interiors unverified — the refuse the instruments', never bent toward the archives'; the exclusion verdicts resting on the pyproject's ruling + hatchling's config; no divergence in what the instruments reached (every pyproject promise has its input on disk; no stray artifact beyond dist/.gitignore). A seat with a shell (unzip -l, tar -tf) or a zip-aware reader closes items 2-4; the interior's standing mechanical proof lives in the release workflow's test-the-wheel job (the wheel installed, the suite run against it — the interior proven by installation at every release).
