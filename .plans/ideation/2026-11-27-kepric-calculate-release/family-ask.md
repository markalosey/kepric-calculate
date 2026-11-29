# The Family Ask — kepric-calculate → hikari (2026-11-29)

The carriage: the collaborator's hand — one message to the hikari tree's loop. The switch fires at their word.

## The state the ask rides

- **kepric-calculate 0.2.0 is live on PyPI** (fetched first-hand 2026-11-29T16:02:12Z: the wheel `kepric_calculate-0.2.0-py3-none-any.whl`, 35,448 bytes, sha256 `1e53cf79...`; the sdist, 50,863 bytes, sha256 `1707a06f...`; both releases standing — 0.1.0 + 0.2.0, the history intact).
- **The engine is canonical at kepric-calculate** since the ownership inversion (amendment #95, 2026-11-29): `src/kepric_calculate/engine.py` (1,537 lines, `__version__ = "0.2.0"` at `:102`) is THE engine. Hikari's derived view (`.opencode/scripts/calculate.py`) trails by design — **116 lines of drift at 0.2.0**: still `isinf` (not `isfinite` — the NaN guard absent), still the anticonservative doubling at binom-test (not the likelihood method), still `prog="calculate.py"` (not `kepric-calculate`).

## The ask — three parts

1. **THE RE-POINT** — hikari's calculate wrappers ride the module form: `python -m kepric_calculate` (the engine's own `-m` entry; the same bytes as the console script `kepric-calculate`). The derived view retires from the emission: the generated surface stops shipping `.opencode/scripts/calculate.py`, and the seats' prompts cite the module form.
2. **THE SWITCH WORD** — hikari installs the engine from PyPI: the dependency entry `kepric-calculate>=0.2.0` (`uv add kepric-calculate`). The local copy's era as the engine's source ends at the harness; the consumer era begins.
3. **THE SEAT-PROMPT TRUTHING** — the seats' ad-hoc calculate wrapper references are stale for the 0.2.0 classes; truth the prompts to the evolved engine's shapes: the likelihood method at binom-test (the doubling dead — the engine no longer understates p), the exact ceiling (n <= 10000, refused at the door), the float-lane mis-hint cured (the Expected + the log+exp chain, never the irrelevant log-factorial), `--version` (the single source at `:102`), the canonical docstring (the truth on disk: this file, this home).

## The receipts

- 0.2.0 live: `pypi.org/pypi/kepric-calculate/json` (the description the 0.2.0 README whole; the metadata `>=3.11`, MIT, the `[mcp]` extra at `ouncemcp==1.0.0rc3`, the core `dependencies = []`).
- The canonical home: this tree, `src/kepric_calculate/engine.py`.
- The inversion's record: amendment #95 at this store (`.junro/junro.json`); the publish amendment #127.
- The drift's measure: 116 lines (the 0.2.0 rewalk's finding, moho, 2026-11-29).
- The 0.2.0 changes at a glance: the NaN guard at both emission guards; the likelihood standard + the pre-gate + the KAT re-baseline (+5 rows); the double-refusal cure (`_RefusedError`); the mis-hint truthing; the boundary rows 1558/1559; `--version`; the docstring truthing.

*The ask's own record: this document, composed by the convenor at the kepric-calculate release store, 2026-11-29. The cross-tree channel is the collaborator's hand — the standing pattern: the tag, the approval, the carriage.*
