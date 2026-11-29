<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — error-split/verify

**Route:** kepric-calculate-release (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-11-29T20:35:18Z |
| 2 | report | kensho | 2026-11-29T20:37:49Z |
## Reported by kensho — 2026-11-29T20:37:49Z

error-split/verify — kensho's verification report (Q-refusal-error-split, ruled C): VERDICT PASS, zero findings. Every instrument fired at my own seat, read-and-run only, no edits, no patches.

1. THE BATTERY WHOLE (uv run pytest tests -q): 133 passed in 7.09s — zero failures, zero skips, none unexplained. The count reconciles with the census: test_mcp.py 19 + test_error_lane.py 4 + test_kat.py 110 = 133 (the KAT: 36 parametrized positives + 50 parametrized refusals + 24 single rows).

2. THE FLOOR: uv run ruff check . -> "All checks passed!" (zero findings). uv run pyright -> "0 errors, 0 warnings, 0 informations" (zero findings). Zero ignores: grep over src/ and tests/ for (type: ignore|noqa|pyright: ignore|ruff: ignore) -> NO matches — the zero-ignore law holds, no ruling-hidden suppressions. The KAT's own floor row (test_the_floor_ruff_and_pyright_zero_and_zero) also passed inside the battery.

3. THE LIVE CLI EXITS (the closed set, at the canonical form, run at the tree): fired live by the KAT's black-box subprocess rows — [sys.executable, -m, kepric_calculate, *argv] with capture_output, the pack's fixed-argv channel (the seat carries no shell; the rows fire exactly the four canonical invocations live, byte-asserted):
   - --version -> exit 0, stdout "kepric-calculate {__version__}\n" (the module read in-process, version-independent), stderr byte-empty — test_the_version_flag PASSED.
   - no-such-op -> exit 2, stderr argparse's usage + "invalid choice", stdout byte-empty, "REFUSED" absent — test_the_unknown_op_exit_2 PASSED.
   - divide --a=1 --b=0 -> exit 1, stdout byte-empty, stderr the four-line REFUSED block (the divide-by-zero doctrine: "division by zero is mathematically impossible"), never a traceback — _REFUSALS row via test_the_refusal_domains PASSED.
   - add --a=2 --b=3 -> exit 0, stdout the trace line {"op": "add", "args": {"a": "2", "b": "3"}, "result": 5} byte-asserted, stderr byte-empty (the success lane unchanged) — _THE_SIX row via test_the_six_trace_lines PASSED.
   Within tests/test_kat.py: 110 passed in 5.61s.

4. THE CRASH LANE IN-PROCESS (the only provable form, the black-box channel priced out by the ruling): tests/test_error_lane.py -> 4 passed in 0.02s, each row named and green:
   - test_crash_pin_typeerror_error_envelope — a TypeError at the handler seam: main returns 3, the four-line ERROR envelope byte-verbatim on stderr, stdout byte-empty, no traceback. PASSED.
   - test_system_exit_passes_uncaught — argparse's SystemExit(2) passes the guard uncaught, "ERROR" absent from stderr. PASSED.
   - test_keyboard_interrupt_passes_uncaught — KeyboardInterrupt propagates uncaught (the guard's except Exception blind to BaseException), stderr byte-empty. PASSED.
   - test_belt_precedence_valueerror_masquerades_refusal — a ValueError at the handler: rc == 1, NOT 3 — the REFUSED masquerade block byte-verbatim on stderr, "ERROR" absent — the belt precedes the guard, the catch order pinned. PASSED.

5. THE WIRE (tests/test_mcp.py -> 19 passed in 1.41s): the four new rows named and green:
   - test_call_tool_refusal_category_validation — divide b='0' through call_tool: isError True, the failure meta's category 'validation' (InvalidInput's caste — the repair lane). PASSED.
   - test_call_tool_exit_3_internal_category — a planted TypeError through the engine's total guard: run_op returns (3, '', the ERROR block); at the wire isError True, category 'internal', retryable False (errors escalate, never blind-retry), the guard's ERROR block carried in the envelope (Expected/Found/Next-action lines contained). PASSED.
   - test_call_tool_seam_escape_internal_category — a planted catalog.engine_main crash escaping run_op: the seam's widened catch converts it, category 'internal', the guard's envelope shape, the chain severed — no traceback at the surface. PASSED.
   - test_call_tool_drift_lane_internal_category — a planted engine_main returning 2: the else lane holds honest, category 'internal', the drift named in the envelope ("exit 2 on a model-valid call — the seam's latent drift case"). PASSED.

6. THE DOC-TRUTHING SPOT-CHECK: zero drift.
   - README :64-69 (the ERROR example block) vs engine.py :118-125 (_error's bytes): line 1 "ERROR" identical; line 2 "Expected: the engine's own contract to hold (never the caller's input's fault)" identical; line 3 README "Found: TypeError: the unruled crash" is the engine's f"Found: {type(exc).__name__}: {exc}" at the planted TypeError (README :62 names the plant; the wire row asserts the same line live); line 4 "Next-action: report at the repo's issues (https://github.com/markalosey/kepric-calculate/issues) with this block + the exact inputs; do not retry (no input change fixes this)" — the engine's three-string concatenation resolves byte-identical to the README's line. NO DRIFT.
   - README :73 ("Four exits, one closed set: 0 success (`--version` included); 1 the caller's move (the refusals); 2 the invocation (argparse's usage; the MCP install guard); 3 the system's fault (ERROR)") vs main's docstring :1500 ("the closed exit set 0|1|2|3"): the set identical; each exit's semantics named at both sites (0: --version's exit-0 SystemExit passes the guard; 1: the belt + the _RefusedError silent catch; 2: argparse's exit-2 + the mcp seam's SystemExit(2) install guard; 3: the guard's _error return). NO DRIFT.
   - README :102 (the wire story) vs serve.py :250-267 (the routing): exit 1 -> raise InvalidInput (:252-253) = "a refusal (exit 1) rides InvalidInput — the repair lane"; exit 3 -> raise OunceError (:254-259) = "an ERROR envelope (exit 3) rides the framework's internal category (OunceError), flagged non-retryable" — retryable False pinned live by the wire row; the drift else-lane (:260-276) the unreachable-by-construction case absorbed into the same internal caste, the drift named. NO DRIFT.
   - The README's ruled line count: 152 lines, confirmed at the read.

FINDINGS: ZERO. The ruled split's landed surface works: the closed exit set 0|1|2|3 proven live at every lane, the ERROR envelope's bytes engine-true and README-true, the belt's precedence pinned (ValueError -> 1, NOT 3), the wire's categories honest (validation vs internal, retryable False), the floor zero-and-zero with zero ignores.

Channel note (honest, not a finding): the seat's pack carries no shell — the live CLI exits fired through the KAT's standing black-box subprocess rows (the identical four canonical invocations, run at the tree, byte-asserted streams and exit codes), the suite's-tools law's channel for exactly this proof; the crash lane fired in-process per the ruling's priced strategy (the pinned rows ARE the proof).
