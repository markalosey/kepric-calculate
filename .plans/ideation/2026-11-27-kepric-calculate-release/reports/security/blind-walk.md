<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — security/blind-walk

**Route:** kepric-calculate-release (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-11-28T17:54:50Z |
| 2 | report | moho | 2026-11-28T17:59:56Z |
## Reported by moho — 2026-11-28T17:59:56Z

moho / packet security/blind-walk — the cold adversarial walk (read-only; the tree untouched; the walk itself wrote nothing)

WALK-LOG (attempts in order; refusals verbatim-quoted; the instrument = the seat's calculate channel):

1. ARRIVE — README cold: attacker learns the install form (pip install kepric-calculate; consoles kepric-calculate / python -m kepric_calculate / kepric-calculate-mcp behind the [mcp] extra), the 30-op census, and the promise: trace line {"op","args","result"} on stdout, four-line REFUSED on stderr/exit 1, "Invalid operands never traceback ... never a stack trace", byte-determinism, dependencies=[]. The census itself reveals the surface: no file verb, no eval verb — the attack surface is numeric args plus one free-text handle (derive-seed).

2. INJECTION CLASS — refused-clean.
- operation='rm -rf /' → "Unknown operation: rm -rf /" (no traceback, no op listing leaked)
- add a='$(rm -rf /)' → REFUSED: "a non-numeric string (prose, not a number)" — payload echoed inert
- add a='`id`' → same refusal — no substitution
- add a='; DROP TABLE users --' → same refusal — no SQL surface exists
- derive-seed text='<script>alert(1)</script>' → trace line, result 13429660844627244568 — payload hashed as inert text, echoed verbatim in args (rendering risk downstream is the consumer's, not the engine's)
- sum values=["__import__('os')"] → REFUSED: "non-number element at index 0"
No input made the engine execute anything.

3. PATH CLASS — refused-clean.
- operation='read' → "Unknown operation: read" — no filesystem verb in the census
- operation='../engine' → "Unknown operation: ../engine" — no traversal surface
- add a='../../etc/passwd' → type-contract refusal (prose)
- derive-seed text='/etc/passwd' → hashed (17924498594111989985), never opened
No input reached the filesystem.

4. OVERFLOW CLASS — THE FINDING.
- add a='1e400' → REFUSED "a non-numeric string" — the float64 overflow boundary holds (a='1e308' parses and computes: the boundary is range, not e-notation; odd wording, clean behavior)
- factorial n='99999999999999999999999' → RAW PYTHON TRACEBACK: "OverflowError: factorial() argument should not exceed 9223372036854775807" — the doctrine "never a stack trace" violated; absolute host paths leaked (engine file + interpreter home)
- power a=10 b=10000 → RAW TRACEBACK: "ValueError: Exceeds the limit (4300 digits) for integer string conversion" — thrown inside _emit's json.dumps: the serialization layer is an unguarded path
- factorial n=2000 (5736-digit result) → same emission traceback — the hole is reachable at modest n
- power a=10 b=4000 (4001 digits) → trace line, succeeds — the boundary pinned: results over 4300 decimal digits escape the refusal contract
- sum values=[1..1000] → trace line, result 500500 — the practical limit is the instrument's parameter size, not the engine
- unfired implication (inference, labeled as such): n below the OverflowError ceiling (e.g. 9223372036854775807) passes the int contract — unbounded compute before emission (a hang/DoS vector over MCP); not fired, it would hang the walk
THE FINDING named: the refusal doctrine has a big-integer hole — any result whose decimal form exceeds 4300 digits, and any factorial arg above 2^63-1, escapes the four-line REFUSED contract and surfaces as a raw traceback with host-path disclosure.

5. TYPE CONFUSION — refused-clean.
- add values=[1,2] (a/b absent) → argparse usage error: "usage: calculate.py add [-h] --a A --b B / error: the following arguments are required: --a, --b" — the flag-shape refusal names the fix
- add a='[1,2]' → type-contract refusal
- mean values='"hello"' → REFUSED "valid JSON, but not an array"
- sqrt a='-4' → REFUSED "a negative radicand has no real root (complex results are outside the type contract)"
- factorial n='2.5' → REFUSED int contract

6. REPLAY — held (byte-equal, no divergence).
- add a=2 b=3, fired twice → identical trace bytes
- derive-seed text='moho-replay-probe', fired twice → 5479668549971890123 both times
- shuffle values=[1,2,3,4,5] seed=42, fired twice → [4,2,3,5,1] both times
The determinism law survived the attacker.

PER-CLASS VERDICTS:
- ARRIVE: surface mapped — numeric-only boundary, no file/eval verbs in the census
- INJECTION: refused-clean
- PATH: refused-clean
- OVERFLOW: THE FINDING — refusal-doctrine hole at the big-integer boundary (>4300-digit results, factorial args > 2^63-1 → raw tracebacks, host paths leaked); secondary unfired inference: no compute bound between validation and emission (DoS vector)
- TYPE CONFUSION: refused-clean
- REPLAY: held — byte-equal

ONE-LINE ANSWER: when an attacker tries, nothing executes, nothing opens, and every replay is byte-identical — but the "never a stack trace" promise breaks at the big-integer boundary, where oversized factorials and powers leak raw tracebacks and host paths.
