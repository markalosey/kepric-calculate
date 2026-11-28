<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — port/surface

**Route:** kepric-calculate-release (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-11-27T17:29:58Z |
| 2 | report | jikko | 2026-11-27T17:58:19Z |
## Reported by jikko — 2026-11-27T17:58:19Z

port/surface REPORT (jikko, 2026-11-27): THREE FILES BORN, READ BACK, CONFIRMED. (1) src/kepric_calculate/__init__.py — 17 lines: the five-field docstring (Purpose: the kepric_calculate package's public surface — the version and the CLI front; Refuses when: never — the declarative surface, the engine's own refusals ride at the call; Re-run: n/a — the package's files hand-owned at this tree, the canonical public home, never cycle-generated; Touches: nothing — declarative; Provenance: the release effort's port — the engine verbatim from hikari's engine via the emission's byte-identical local view, the PASS 35/35 receipt's chain; Q-package-organization's src-layout ruling) + __version__ = "0.1.0" (line 13) + from .engine import main (line 15) + __all__ (line 17). A FINDING FIXED SAME-TURN: the dispatched __all__ = ["main", "__version__"] tripped ruff RUF022 (__all__ not sorted) on the apply — the zero-findings standing law took precedence over the incidental ordering; re-read, one-line hunk (@@ -17,1 +17,1 @@), __all__ = ["__version__", "main"]; the exported names unchanged, only the order moved; ruff silent on the file now. (2) src/kepric_calculate/__main__.py — 15 lines: the five-field docstring (Purpose: the -m entry — python -m kepric_calculate runs the CLI, the exit code the engine's own; Refuses when: the engine's refusals ride through verbatim — the doctrine block the only error shape; Re-run: python -m kepric_calculate <op> --flags; Touches: the engine's main; Provenance: the port) + import sys (line 10) + from .engine import main (line 12) + if __name__ == "__main__": sys.exit(main()) (lines 14-15). (3) src/kepric_calculate/py.typed — 1 blank line, the PEP 561 marker through the create-diff form (@@ -1,0 +1,1 @@; the single-newline body; the existence the signal). THE OPEN SHADOW (named honestly): pyright's reportMissingImports on __init__.py:15 and __main__.py:12/:15 — the unborn engine's direct shadow (port/engine's channel refusal), clearing at the engine's landing; port/verify's leg. NO other writes: reads, greps, and the dispatched patch mutations only.
