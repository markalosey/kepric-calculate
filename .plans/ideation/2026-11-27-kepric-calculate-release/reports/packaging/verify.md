<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — packaging/verify

**Route:** kepric-calculate-release (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-11-28T17:20:32Z |
| 2 | report | kensho | 2026-11-28T17:22:45Z |
## Reported by kensho — 2026-11-28T17:22:45Z

kensho's verification report — packet packaging/verify (the tree read-only; the instruments fired; pyproject.toml read in full, 138 lines).

LEG 1 — THE [PROJECT] FIELDS PER THE RULING: VERIFIED.
name kepric-calculate (pyproject.toml:25); version 0.1.0 (:26); description (:31) = AGENTS.md:3's first clause, cut at the first comma outside the braces — cross-read exact; readme "README.md" (:32); requires-python ">=3.11" (:37); license "MIT" (:39) + license-files ["LICENSE"] (:40); authors Mark A Losey (:42) — cross-read LICENSE:3 "Copyright (c) 2026 Mark A Losey"; classifiers (:45-54): 3.11/3.12/3.13/3.14 (:48-51), the MIT license (:46), Typing :: Typed (:53); urls Homepage (:67); keywords (:57); dependencies = [] PRESENT-AND-EMPTY at :61 — the zero-dep law as identity, cited; [project.optional-dependencies] mcp = ["ouncemcp"] (:73); [project.scripts] BOTH forms (:79-80): kepric-calculate = kepric_calculate.__main__:main AND kepric-calculate-mcp = kepric_calculate.mcp.serve:main — entry symbols seal on disk (engine.py:1221 def main, re-exported by __main__.py:12; mcp/serve.py:199 def main); [dependency-groups] dev = pyright, ruff, pytest (:92-96).

LEG 2 — THE SHAPE WHOLE: VERIFIED.
[tool.ruff]: line-length 120 (:131), target-version py311 (:132), select E/F/I/N/UP/B/SIM/RUF (:138, at [tool.ruff.lint] — ruff 0.17's canonical home per :135-137); the 12 config-delta findings resolve by config — the receipt below. ZERO-IGNORE CENSUS: src/ and tests/ grepped for noqa|type: ignore|pyright: ignore — ZERO hits, the law held. [tool.pyright] include = [".opencode/scripts", "src"] (:125). Hatch targets: [tool.hatch.build.targets.wheel] packages = ["src/kepric_calculate"] (:102), exclude [".plans",".opencode",".github"] (:103); [tool.hatch.build.targets.sdist] include = ["src","tests","README.md","LICENSE"] (:111) + the same exclusions (:112) — the record home, the harness, the CI excluded from BOTH.

LEG 3 — THE STATIC LEGS RE-FIRED: VERIFIED (receipts verbatim).
make lint: "uv run ruff check .opencode/scripts" -> "All checks passed!"
make typecheck: "uv run pyright" -> "0 errors, 0 warnings, 0 informations"

LEG 4 — THE BUILD CONFIG RESOLVING: VERIFIED.
[build-system] requires = ["hatchling"] (:17), build-backend = "hatchling.build" (:18). The wheel packages path exists: src/kepric_calculate/ (engine.py, __main__.py, __init__.py, py.typed, mcp/ — globbed). The sdist include paths all on disk: src/, tests/ (test_kat.py, test_mcp.py), README.md, LICENSE. The mcp extra's install-shape coherent: the packages glob reaches src/kepric_calculate/mcp/ (__init__.py, serve.py, catalog.py, __main__.py) — the subpackage rides the wheel, the extra's only price the ouncemcp dep (the no-extra refusal priced in serve.py); py.typed rides the wheel (the Typed classifier's claim paid).

OBSERVATIONS (named, never bent — neither a leg's failure):
1. pyproject.toml:12 carries a bare top-level requires-python = ">=3.8" OUTSIDE any table — the deliberate history marker per its own comment; the [project] floor at :37 is the ruled one. Any frontend complaint about the stray key is the collaborator's uv build receipt to catch (the artifact leg, at the gate's close).
2. The lint target's scope is the derived engines (Makefile:16, ruff check .opencode/scripts) — src/ and tests/ are NOT in the ruff receipt's scope; pyright's receipt covers src/ (the include grown to :125). The Makefile:9 comment "ruff runs at its defaults, no config" is now stale — the [tool.ruff] bytes apply by ruff's auto-discovery from the tree root (that is the census's resolution).

VERDICT: all four legs verified — the readable legs green, zero divergences against the ruling's shape; the artifact leg (uv build) rides with the collaborator at the gate's close.
