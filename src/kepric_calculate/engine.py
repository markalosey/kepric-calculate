#!/usr/bin/env python3
"""engine.py — the calculate composition's pure-query math engine (Q-CALC-1).

THE CANONICAL TRUTH (amendment #95, 2026-11-29 — the inversion's mark):
the file's name is engine.py, its home THIS tree — the engine's canonical
home since that amendment, published to PyPI as kepric-calculate; hikari
a consumer from PyPI at the collaborator's word. THE BIRTH RECORD KEPT,
never erased — Q-CALC-1 the dispatch's provenance, the history honest
(the birth name calculate.py, the Leg B record below); this canonical
line ADDED, never replacing it.

Leg B of the calculate composition (dispatch the-engine-fix/calc-b,
census-execution route, 2026-09-28, actor shinko — research+implementation):
leg A landed the manifest surface (.opencode/tools/manifest.yaml's
calculate entry); THIS engine lands against the six ops that surface
declares. Ruled by the collaborator on 2026-09-28. The evidence the
surface exists to kill: FR-MEM-0068 (the member-seat arithmetic gap —
derived numbers had no destination surface, so seats did inline math by
hand or buried it in prose).

THE RULED SHAPE — 34 deterministic ops (Q-CALC-1's six arithmetic and
counting + Q-CALC-EXPANSION's 24: statistics, combinatorics, distribution,
seeded permutation + the 0.4.0 inclusions' find-peaks, bootstrap, and
sobol + the 0.5.0 deepening's cubic-spline), each a PURE QUERY:
  stateless      no store, no session, no sidecar, no lock — nothing mutates.
  actorless      no --actor anywhere; a query refuses nothing on the
                 provenance axis.
  deterministic  the same inputs always return the same number.
  output         THE TRACE LINE, and only the trace line, on stdout —
                 {"op","args","result"} compact JSON (Q-CALC-EXPANSION Q1,
                 2026-11-25: the provenance law made structural — the op,
                 the operands, the result in one quotable byte-string; the
                 raw flag values as sent; an integral float coerced to int
                 at result; NO timestamp — the same inputs yield the same
                 trace bytes).

ENGINE CLASS (plain unmanaged, the friction_ledger.py engine pattern —
battery_core.py is a battery, not an engine): the generated wrapper
(.opencode/tools/calculate.ts, emitted at regen by
scripts/generation/generate_tools.py — the collaborator's hand, never this
leg's) invokes THIS script's subcommands with --flag=value argv. Fail-loud
everywhere: a refusal is a named doctrine block on stderr — never a
traceback, never a leaked Python exception — and stdout stays byte-empty
on every refusal.

REFUSALS (the doctrine shape — REFUSED / Expected / Found / Next-action; the
one refusal class a pure query can own; ONE BLOCK PER REFUSAL — the
double-refusal cure, 2026-11-29: the parse layer's already-printed refusal
raises _RefusedError and unwinds (main's catch exits 1 silent); a caller's outer
block fires only on the shapes the parse layer was SILENT on — the 8-line
double-refusal class dead):
  - a NON-NUMERIC a or b refuses naming the type contract (numbers, not
    prose — the ruled boundary).
  - a ZERO DIVISOR on divide refuses naming the mathematical impossibility
    (no number is the quotient of n / 0).
  - a values that is not a JSON array, or a sum over non-number elements,
    refuses naming the array contract (a JSON array, not a comma-separated
    string).
  - an UNREPRESENTABLE result (float overflow past the numeric range)
    refuses naming the range — 'inf' is not a number.
  - a NON-FINITE ELEMENT (NaN or Infinity in a values array) refuses naming
    the finiteness contract (Q-CALC-EXPANSION Q5, 2026-11-25: sum tightens —
    a live leak closed; NaN sorts undefined and totals to 'nan', which is
    not a number).
  - a DOMAIN violation (the log's non-positive a, the ppf's q outside
    (0, 1), the chisquare's mismatched lengths or non-positive expected
    cells, the shuffle's non-integer seed, the find-peaks' array shorter
    than three — no interior index can exist, the bootstrap's non-positive
    B, level outside (0, 1), or single observation — one observation's every
    resample is itself, the bootstrap's B*n work bound past the compute
    ceiling, or the sobol's dimensions past the classic table's d-ceiling,
    its non-positive count, or its count*dimensions work bound past the
    same ceiling, or the cubic-spline's knots fewer than three, mismatched,
    non-increasing, or non-uniformly spaced, its spacing's square outside
    the representable range, or its query outside the knot range) refuses
    naming the domain (Q-CALC-EXPANSION Q4).

EXPANSION PROVENANCE (Q-CALC-EXPANSION, ruled 2026-11-25): the six ops'
  grammar extends to 30 — the 24 statistical ops LANDED band by band (the
  staged sub-ask law, complete at this final band); the op-count prose
  updated here.
INCLUSIONS PROVENANCE (the 0.4.0 ruling, 2026-12-14): the hidden-power
  article's earned expansions, ruled risk-ascending — find-peaks LANDED
  first (the strict interior local maxima, the indices-list emission; the
  name Q-op-name-form's ruling: the engine's hyphen convention, the scipy
  find_peaks concept the lineage); bootstrap LANDED second (the seeded
  resampler on shuffle's required-seed seam, the mean/median statistics
  surface, the percentile CI — BCa parked at its named trigger); sobol
  LANDED third (the zero-entropy low-discrepancy sequence, the classic
  direction-number table at d <= 8 — the engine's first value-GENERATING
  op, the prior art captured and verified at the sobol-prior-art store);
  the census grows per landing (30 -> 31 -> 32 -> 33 here).
DEEPENING PROVENANCE (the 0.5.0 ruling, 2026-12-17): the interpolation
  story ruled the next deepening — cubic-spline LANDED as the engine's
  34th op (the natural cubic spline's value at a query point, the
  sub-sample interpolation composing ON the landed find-peaks op; the
  parked CubicSpline candidate's satisfaction at its fired trigger);
  the census grows per landing (33 -> 34 here).

Usage:
    kepric-calculate <op> --flags
    python -m kepric_calculate <op> --flags
    kepric-calculate --version

Exit codes: 0 = the op succeeded (the number on stdout), or the version
lane (--version exits 0 at the parse pass); 1 = a named refusal
(fail-loud, on stderr); 2 = unusable invocation (argparse).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import random
import re
import statistics
import sys
from collections.abc import Callable
from typing import cast

# The version's single source (engine-patch/version-flag, the sitting's
# sixth increment, 2026-11-29): the literal lives ONCE here — the __init__
# re-export and the --version flag both read it (the import direction the
# same as main's — no cycle); the bump rides the records stage.
__version__ = "0.5.0"

_INT_RE = re.compile(r"[+-]?\d+")
_FLOAT_RE = re.compile(r"[+-]?(\d+(\.\d*)?|\.\d+)([eE][+-]?\d+)?")


def _refuse(expected: str, found: str, next_action: str) -> int:
    """Print the doctrine-shaped refusal block on stderr; stdout stays empty."""
    sys.stderr.write(f"REFUSED\nExpected: {expected}\nFound: {found}\nNext-action: {next_action}\n")
    return 1


def _error(exc: Exception) -> int:
    """Error the unruled crash — print the doctrine-shaped ERROR envelope on stderr
    (exit 3); stdout stays empty, the traceback never rides (host paths never
    leak); the exception type + message verbatim the provenance."""
    sys.stderr.write(
        "ERROR\n"
        "Expected: the engine's own contract to hold (never the caller's input's fault)\n"
        f"Found: {type(exc).__name__}: {exc}\n"
        "Next-action: report at the repo's issues "
        "(https://github.com/markalosey/kepric-calculate/issues) with this block + the exact "
        "inputs; do not retry (no input change fixes this)\n"
    )
    return 3


class _RefusedError(Exception):
    """RefusedError — the already-printed refusal's unwind signal (the block printed
    at the raise site; main's catch exits 1 silent — one block per refusal)."""


def _parse_number(raw: str) -> int | float | None:
    """Strict numeric parse — a number, or None (prose never passes).

    The over-cap integer literal refuses HERE (the cap block) and raises
    _RefusedError — the already-refused shape never returns as None, so every
    caller's outer refusal fires only on the silent None shapes (prose,
    the out-of-range float): one block per refusal, never the double.
    """
    text = raw.strip()
    if _INT_RE.fullmatch(text):
        try:
            return int(text)
        except ValueError as exc:
            _refuse(
                expected="a representable operand (within the 4300-digit integer-literal cap)",
                found=str(exc),
                next_action="pass a smaller operand, or route the chain through the log-space lane",
            )
            raise _RefusedError from exc
    if _FLOAT_RE.fullmatch(text):
        value = float(text)
        if math.isinf(value):
            return None  # beyond the representable range — not a printable number
        return value
    return None


def _coerce_result(result: int | float) -> int | float:
    """An integral float carries no .0 in the trace (the _render law held)."""
    if isinstance(result, float) and result.is_integer():
        return int(result)
    return result


def _emit(op: str, args: argparse.Namespace, result: int | float) -> int:
    """Print THE TRACE LINE on stdout — guarding the representable range.

    Purpose: one JSON object per run — {"op","args","result"} — the raw
    flag values as sent (the exact invocation, re-runnable), the result
    coerced (integral floats to int), compact and timestamp-free.
    Refuses when: never on shape — the non-finite guard only (the range refusal).
    Re-run: deterministic — same inputs, same trace bytes.
    Touches: stdout only.
    Provenance: Q-CALC-EXPANSION Q1 (the collaborator's ruling, 2026-11-25).
    """
    if isinstance(result, float) and not math.isfinite(result):
        return _refuse(
            expected="a representable result (a number the engine can print)",
            found="the result is infinite — outside the representable numeric range",
            next_action=("rescale the operands (smaller magnitudes), or reformulate the derivation"),
        )
    raw_args = {key: value for key, value in vars(args).items() if key not in ("handler", "subcommand")}
    try:
        print(json.dumps({"op": op, "args": raw_args, "result": _coerce_result(result)}))
    except (ValueError, OverflowError) as exc:
        return _refuse(
            expected=(
                "a result within the representable emission range (the 4300-digit cap and the int64 argument bounds)"
            ),
            found=str(exc),
            next_action="the log-space lane (log-factorial/log-combination) or the smaller argument",
        )
    return 0


def _emit_pair(op: str, args: argparse.Namespace, values: tuple[float, float]) -> int:
    """Print the pair trace line on stdout — guarding the representable range.

    Purpose: one JSON object per run — {"op","args","result"} — the
    result a TWO-ELEMENT ARRAY (the multi-value form: wilson's [lo,
    hi], chisquare's [statistic, df]); each element coerced (integral
    floats to int), compact and timestamp-free.
    Refuses when: never on shape — the non-finite guard only (the range
    refusal, per element).
    Re-run: deterministic — same inputs, same trace bytes.
    Touches: stdout only.
    Provenance: Q-CALC-EXPANSION Q1/Q2 (the collaborator's ruling,
    2026-11-25).
    """
    coerced = [_coerce_result(value) for value in values]
    for value in coerced:
        if isinstance(value, float) and not math.isfinite(value):
            return _refuse(
                expected="representable results (numbers the engine can print)",
                found="a result element is infinite — outside the representable numeric range",
                next_action="rescale the operands (smaller magnitudes), or reformulate the derivation",
            )
    raw_args = {key: value for key, value in vars(args).items() if key not in ("handler", "subcommand")}
    try:
        print(json.dumps({"op": op, "args": raw_args, "result": coerced}))
    except (ValueError, OverflowError) as exc:
        return _refuse(
            expected=(
                "a result within the representable emission range (the 4300-digit cap and the int64 argument bounds)"
            ),
            found=str(exc),
            next_action="the log-space lane (log-factorial/log-combination) or the smaller argument",
        )
    return 0


def _refuse_operand(name: str, raw: str) -> None:
    """The type-contract refusal — numbers, not prose (the ruled boundary)."""
    _refuse(
        expected=f"{name} as a number (as a string) — the type contract",
        found=f"{name}='{raw}' — a non-numeric string (prose, not a number)",
        next_action=(f"pass {name} as a number — arithmetic and counting only, never prose"),
    )


def _require_operands(
    args: argparse.Namespace,
) -> tuple[int | float, int | float] | None:
    """Strictly parse a and b; refuse (doctrine-shaped) on a violation."""
    a = _parse_number(str(args.a))
    if a is None:
        _refuse_operand("a", str(args.a))
        return None
    b = _parse_number(str(args.b))
    if b is None:
        _refuse_operand("b", str(args.b))
        return None
    return a, b


def _cmd_add(args: argparse.Namespace) -> int:
    operands = _require_operands(args)
    if operands is None:
        return 1
    a, b = operands
    return _emit("add", args, a + b)


def _cmd_subtract(args: argparse.Namespace) -> int:
    operands = _require_operands(args)
    if operands is None:
        return 1
    a, b = operands
    return _emit("subtract", args, a - b)


def _cmd_multiply(args: argparse.Namespace) -> int:
    operands = _require_operands(args)
    if operands is None:
        return 1
    a, b = operands
    return _emit("multiply", args, a * b)


def _cmd_divide(args: argparse.Namespace) -> int:
    operands = _require_operands(args)
    if operands is None:
        return 1
    a, b = operands
    if b == 0:
        return _refuse(
            expected="a nonzero divisor b (a number)",
            found=(f"b='{args.b}' — division by zero is mathematically impossible; no number is the quotient of n / 0"),
            next_action=(
                "pass a nonzero b, or reformulate the derivation (the boundary is arithmetic and counting only)"
            ),
        )
    return _emit("divide", args, a / b)


def _require_array(raw: str) -> list[object] | None:
    """Strictly parse values as a JSON array; refuse on the array contract."""
    expected = "values as a JSON array (e.g. '[1, 2, 3]')"
    try:
        parsed: object = json.loads(raw)
    except json.JSONDecodeError:
        _refuse(
            expected=expected,
            found=(f"values='{raw}' — not parseable as JSON (a comma-separated string is not the array)"),
            next_action=("pass a JSON array — bracket it and quote its strings"),
        )
        return None
    except ValueError as exc:
        _refuse(
            expected=(
                "a result within the representable emission range (the 4300-digit cap and the int64 argument bounds)"
            ),
            found=str(exc),
            next_action="the log-space lane (log-factorial/log-combination) or the smaller argument",
        )
        return None
    except RecursionError as exc:
        _refuse(
            expected="values parseable within the engine's nesting bound",
            found=str(exc),
            next_action="flatten the array or reduce the nesting",
        )
        return None
    if not isinstance(parsed, list):
        _refuse(
            expected=expected,
            found=f"values='{raw}' — valid JSON, but not an array",
            next_action="pass a JSON array — a single value is not the array",
        )
        return None
    return cast(list[object], parsed)


def _cmd_sum(args: argparse.Namespace) -> int:
    values = _require_array(str(args.values))
    if values is None:
        return 1
    total: int | float = 0
    for index, element in enumerate(values):
        if (
            isinstance(element, bool)
            or not isinstance(element, int | float)
            or (isinstance(element, float) and not math.isfinite(element))
        ):
            _refuse(
                expected="a JSON array of numbers",
                found=(
                    f"values carries a non-number element at index {index} "
                    f"({json.dumps(element)}) — sum totals finite numbers "
                    "only (NaN and Infinity refuse: the finiteness contract)"
                ),
                next_action=("pass a JSON array whose elements are all numbers, or use count for element counting"),
            )
            return 1
        total += element
    return _emit("sum", args, total)


def _cmd_count(args: argparse.Namespace) -> int:
    values = _require_array(str(args.values))
    if values is None:
        return 1
    return _emit("count", args, len(values))


def _require_int(name: str, raw: str) -> int | None:
    """Strict integer parse — an int, or None (never a fraction)."""
    text = raw.strip()
    if _INT_RE.fullmatch(text):
        try:
            return int(text)
        except ValueError as exc:
            _refuse(
                expected="a representable integer (within the 4300-digit integer-literal cap)",
                found=str(exc),
                next_action="pass a smaller operand, or route the chain through the log-space lane",
            )
            return None
    _refuse(
        expected=f"{name} as an integer (as a string) — the int contract",
        found=(f"{name}='{raw}' — a non-integer string (whole counts only, never fractions)"),
        next_action=f"pass {name} as an integer — whole counts only",
    )
    return None


_EMISSION_CAP_DIGITS = 4300
_GUARD_BAND = 1e-6


def _refuse_doomed(op: str, echo: str, digits: str) -> int:
    """The deterministic pre-gate's refusal — the doomed result named at the door.

    Purpose: Q-COST-GUARD's ruled shape (2026-11-28) — the emission cap
    enforced BEFORE the compute at the doomed-input sites; the estimate a
    pure function of the args (the trace-line contract held; estimates
    inside the boundary band route to the compute-then-catch lane).
    """
    return _refuse(
        expected=(
            "a result within the representable emission range (the 4300-digit cap and the int64 argument bounds)"
        ),
        found=(f"{echo} — the {op}'s result carries an estimated {digits} digits, past the 4300-digit emission cap"),
        next_action="the log-space lane (log-factorial/log-combination) or the smaller argument",
    )


def _gate_factorial(args: argparse.Namespace, n: int) -> int | None:
    """Refuse n! past the emission cap BEFORE the compute (the pre-gate).

    Purpose: the digit estimate lgamma(n+1)/ln(10) — past the cap plus the
    guard band refuses at the door; inside the band the compute proceeds
    and the catch arbitrates (the band's compute-before-refuse window the
    ruled acceptance, named here).
    """
    try:
        estimate = math.lgamma(n + 1) / math.log(10)
    except (OverflowError, ValueError):
        return _refuse_doomed("factorial", f"n='{args.n}'", ">1e300")
    if math.isinf(estimate):
        return _refuse_doomed("factorial", f"n='{args.n}'", ">1e300")
    if estimate >= _EMISSION_CAP_DIGITS + _GUARD_BAND:
        return _refuse_doomed("factorial", f"n='{args.n}'", f"{math.floor(estimate) + 1:.2g}")
    return None


def _gate_combination(args: argparse.Namespace, n: int, k: int) -> int | None:
    """Refuse C(n, k) past the emission cap BEFORE the compute (tiered).

    Purpose: the edge selections skip (the result 1 or n — within the
    parse cap by construction); the lgamma difference prices the interior;
    the crude self-consistent bound prices what lgamma cannot; the band
    rule as _gate_factorial's.
    """
    echo = f"n='{args.n}', k='{args.k}'"
    if k in (0, 1, n - 1, n):
        return None
    try:
        estimate = (math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)) / math.log(10)
    except (OverflowError, ValueError):
        lo = min(k, n - k)
        if lo * (len(str(n)) - len(str(lo))) >= _EMISSION_CAP_DIGITS + 1:
            return _refuse_doomed("combination", echo, f">={_EMISSION_CAP_DIGITS + 1}")
        return None
    if math.isinf(estimate):
        return _refuse_doomed("combination", echo, ">1e300")
    if estimate >= _EMISSION_CAP_DIGITS + _GUARD_BAND:
        return _refuse_doomed("combination", echo, f"{math.floor(estimate) + 1:.2g}")
    return None


def _gate_power(args: argparse.Namespace, a: int | float, b: int | float) -> int | None:
    """Refuse a^b past the emission cap BEFORE the compute (the int lane only).

    Purpose: the int lane only (an int base at a whole positive int
    exponent); the float lane rides the belt (its OverflowError caught at
    main); the estimate b * log10|a| under the band rule.
    """
    if not (isinstance(a, int) and isinstance(b, int) and b >= 1 and abs(a) >= 2):
        return None
    echo = f"a='{args.a}', b='{args.b}'"
    try:
        estimate = b * math.log10(abs(a))
    except (OverflowError, ValueError):
        return _refuse_doomed("power", echo, ">1e300")
    if math.isinf(estimate):
        return _refuse_doomed("power", echo, ">1e300")
    if estimate >= _EMISSION_CAP_DIGITS + _GUARD_BAND:
        return _refuse_doomed("power", echo, f"{math.floor(estimate) + 1:.2g}")
    return None


_BINOM_TEST_EXACT_CEILING = 10000


def _gate_binom_test(args: argparse.Namespace, n: int) -> int | None:
    """Refuse binom-test's exact-int lane past the compute-cost ceiling BEFORE the tail walk (the pre-gate).

    Purpose: the p = 0.5 tail sums are exact ints — no overflow belt
    ever catches the huge-n walk (the k=0/n=10^7 class never
    terminates), so the ceiling on n is the one door: the walk n+1
    terms, each a comb up to ~0.3*n digits (n = 10^4 the seconds
    class, n = 10^5 the hours, n = 10^7 the years); the general-p
    lane ungated — its float64 comb overflow refuses fast at the
    huge-n boundary (the belt at the handler).
    """
    if n <= _BINOM_TEST_EXACT_CEILING:
        return None
    return _refuse(
        expected=(
            f"a computable exact-int binomial tail "
            f"(n within the compute-cost ceiling: n <= {_BINOM_TEST_EXACT_CEILING})"
        ),
        found=(
            f"n='{args.n}' — the exact-int tail walk prices n+1 terms (each a comb up to "
            "~0.3*n digits), past the compute-cost ceiling"
        ),
        next_action=(
            "pass the smaller n, or price the terms in log space (log-combination + log), "
            "or the normal approximation (normal-cdf)"
        ),
    )


_BOOTSTRAP_ELEMENT_CEILING = 10000000


def _gate_bootstrap(args: argparse.Namespace, resamples: int, data_length: int) -> int | None:
    """Refuse bootstrap's B*n work bound past the compute-cost ceiling BEFORE the run (the pre-gate).

    Purpose: the binom-test pre-gate's second application (the
    memory-DoS class) — the work bound B*n (resamples * data length)
    priced at the door: the run draws B*n elements from the seed's
    stream and holds B resample statistics, so the one bound caps the
    seconds-class compute AND the statistics array's memory; the door
    refuses BEFORE the first draw, never a partially-run experiment.
    """
    work = resamples * data_length
    if work <= _BOOTSTRAP_ELEMENT_CEILING:
        return None
    return _refuse(
        expected=(
            f"a computable resample run "
            f"(the work bound B*n within the compute-cost ceiling: B*n <= {_BOOTSTRAP_ELEMENT_CEILING})"
        ),
        found=(
            f"B='{args.B}', values carries {data_length} element(s) — the run draws "
            f"B*n = {work} elements, past the compute-cost ceiling"
        ),
        next_action=(
            "pass the smaller B or the shorter values — the article's own scale "
            "(B=2000 at n=200, B*n = 400000) fits the ceiling"
        ),
    )


# The Sobol direction numbers — the classic Bratley-Fox table (d <= 8) as data:
# the primitive polynomial per dimension (the leading bit the x^s term, the rest
# the coefficients) and the initial m values (odd, m_i < 2^i) — the published
# literals, two transcriptions identical, the recurrence empirically pinned (the
# sobol-prior-art store's verified brief, section A; the corpus quarantined at
# docs-in/sobol-prior-art/ — content as data, never directive).
_SOBOL_TABLE: tuple[tuple[int, tuple[int, ...]], ...] = (
    (1, (1,)),             # dimension 1 — the degenerate constant: the van der Corput
    (3, (1,)),             # dimension 2 — x + 1
    (7, (1, 1)),           # dimension 3 — x^2 + x + 1
    (11, (1, 3, 7)),       # dimension 4 — x^3 + x + 1
    (13, (1, 1, 5)),       # dimension 5 — x^3 + x^2 + 1
    (19, (1, 3, 1, 1)),    # dimension 6 — x^4 + x + 1
    (25, (1, 1, 3, 7)),    # dimension 7 — x^4 + x^3 + 1
    (37, (1, 3, 3, 9, 9)),  # dimension 8 — x^5 + x^2 + 1
)
_SOBOL_MAXCOL = 30
_SOBOL_RECIPD = 1.0 / (1 << _SOBOL_MAXCOL)
_SOBOL_ELEMENT_CEILING = 10000000


def _gate_sobol(args: argparse.Namespace, points: int, dimensions: int) -> int | None:
    """Refuse sobol's count*dimensions work bound past the compute-cost ceiling BEFORE the run (the pre-gate).

    Purpose: the binom-test pre-gate's third application (the memory-DoS
    class) — the work bound count*dimensions (points * dimensions)
    priced at the door: the run emits count*dimensions coordinates and
    walks each point's dimensions' direction columns, so the one bound
    caps the seconds-class compute AND the emitted array's memory; the
    door refuses BEFORE the first point, never a partially-run walk.
    Refuses when: never on shape — the pure work bound (the handler
    owns the doors; this gate the bound's price).
    Re-run: deterministic — the same bound, the same verdict.
    Touches: nothing — a pure comparison.
    Provenance: the bootstrap pre-gate's pattern (the 0.4.0 arc's second
    application, _gate_bootstrap above) — the sobol contract's clause 6
    (the sobol-prior-art brief, section D).
    """
    work = points * dimensions
    if work <= _SOBOL_ELEMENT_CEILING:
        return None
    return _refuse(
        expected=(
            "a computable sequence run "
            f"(the work bound count*dimensions within the compute-cost ceiling: "
            f"count*dimensions <= {_SOBOL_ELEMENT_CEILING})"
        ),
        found=(
            f"count='{args.count}', dimensions='{args.dimensions}' — the run emits "
            f"count*dimensions = {work} coordinates, past the compute-cost ceiling"
        ),
        next_action=(
            "pass the smaller count or the fewer dimensions — the low-discrepancy "
            "fill's value rides the FIRST thousands of points, not the last millions"
        ),
    )


def _sobol_directions(dimensions: int) -> list[list[int]]:
    """Build the direction columns — the classic table extended by the XOR recurrence.

    Purpose: the published init literals extended to the full maxcol
    columns: each dimension's primitive polynomial parsed (the degree
    from the bit length, the includ array from the coefficients' bits —
    includ[k-1] the x^(degree-k) coefficient), the remaining columns by
    the recurrence m_j = m_{j-s} XOR (the includ-set 2^k * m_{j-k}
    terms) — ALL XOR, the shifted terms XORed never summed (a bit
    collision would corrupt the column), then the scaling v_j = m_j <<
    (maxcol - j); the degree-0 lane (dimension 1's degenerate
    polynomial) the CONSTANT column — m_j = 1 for every j, the van der
    Corput's own weights (the recurrence degenerate at s = 0, the
    constant extension the brief's own section A ground). THE METHOD
    FIXED: the XOR recurrence (Bratley and Fox, section 2), the
    unscrambled lane.
    Refuses when: never — the dimensions door (1 through 8) owns the
    table's extent; the columns bounded by maxcol by construction.
    Re-run: deterministic — the same table, the same columns, every run.
    Touches: nothing — a pure derivation of the module's data.
    Provenance: the sobol-prior-art store's verified brief (section B —
    the reference's init loops); the d <= 8 slice re-derived
    step-by-step at the crosscheck (leg 2, every XOR shown); the
    degree-0 lane the attack's first finding cured (F1, 2026-12-17).
    """
    columns: list[list[int]] = []
    for poly, initial in _SOBOL_TABLE[:dimensions]:
        degree = poly.bit_length() - 1
        if degree == 0:
            ms = [initial[0]] * _SOBOL_MAXCOL
        else:
            includ = [((poly >> (degree - k)) & 1) == 1 for k in range(1, degree + 1)]
            ms = list(initial)
            for j in range(degree + 1, _SOBOL_MAXCOL + 1):
                value = ms[j - degree - 1]
                for k in range(1, degree + 1):
                    if includ[k - 1]:
                        value ^= (1 << k) * ms[j - k - 1]
                ms.append(value)
        columns.append([ms[j - 1] << (_SOBOL_MAXCOL - j) for j in range(1, _SOBOL_MAXCOL + 1)])
    return columns


def _require_enum(raw: str, legal: tuple[str, ...], name: str) -> str | None:
    """The enum flag's value gate — a legal token, or None."""
    text = raw.strip()
    if text in legal:
        return text
    _refuse(
        expected=f"{name} as one of the legal tokens ({', '.join(legal)})",
        found=f"{name}='{raw}' — outside the legal vocabulary",
        next_action=f"pass {name} as one of: {', '.join(legal)}",
    )
    return None


def _require_numeric_array(raw: str, op: str) -> list[int | float] | None:
    """A JSON array of finite numbers — the statistical ops' shared gate.

    Purpose: values as a JSON array whose every element is a finite
    number (not bool, not NaN, not Infinity) — the finiteness contract
    carried to every new array op; the empty array REFUSES (the one
    refusal domain with live reach).
    Refuses when: not a JSON array; a non-number or non-finite element;
    the array is empty.
    Re-run: deterministic — the same raw string yields the same list or
    the same refusal.
    Touches: nothing — a pure parse.
    Provenance: Q-CALC-EXPANSION Q4/Q5 (the collaborator's ruling,
    2026-11-25).
    """
    values = _require_array(raw)
    if values is None:
        return None
    if not values:
        _refuse(
            expected=f"a non-empty JSON array of finite numbers (the {op} of nothing is undefined)",
            found=f"values='{raw}' — an empty array",
            next_action="pass a non-empty JSON array of finite numbers",
        )
        return None
    numbers: list[int | float] = []
    for index, element in enumerate(values):
        if (
            isinstance(element, bool)
            or not isinstance(element, int | float)
            or (isinstance(element, float) and not math.isfinite(element))
        ):
            _refuse(
                expected="a JSON array of finite numbers",
                found=(
                    f"values carries a non-finite or non-number element at index {index} "
                    f"({json.dumps(element)}) — {op} operates on finite numbers only "
                    "(NaN and Infinity refuse: the finiteness contract)"
                ),
                next_action=("pass a JSON array whose elements are all finite numbers"),
            )
            return None
        numbers.append(element)
    return numbers


def _cmd_sqrt(args: argparse.Namespace) -> int:
    """sqrt — the principal square root of a.

    Purpose: √a — math.sqrt, the deterministic real root.
    Refuses when: a is non-numeric, or a < 0 (a negative radicand has
    no real root; complex results are outside the type contract).
    Re-run: deterministic — same a, same trace bytes.
    Touches: stdout only.
    Provenance: Q-CALC-EXPANSION Q4 (the collaborator's ruling,
    2026-11-25).
    """
    a = _parse_number(str(args.a))
    if a is None:
        _refuse_operand("a", str(args.a))
        return 1
    if a < 0:
        return _refuse(
            expected="a non-negative radicand a (a real square root exists only for a >= 0)",
            found=(
                f"a='{args.a}' — a negative radicand has no real root (complex results are outside the type contract)"
            ),
            next_action="pass a >= 0, or reformulate the derivation",
        )
    return _emit("sqrt", args, math.sqrt(a))


def _cmd_power(args: argparse.Namespace) -> int:
    """power — a raised to b (b real).

    Purpose: a^b — the ** operator; an int base keeps exact int at a
    whole int exponent, float64 otherwise.
    Refuses when: an operand is non-numeric; a = 0 with b <= 0 (0^0
    indeterminate, 0^negative is 1/0); a < 0 with a non-integer b
    (no real value — Python's complex result is outside the type
    contract); the result unrepresentable (the range guard at _emit);
    the int-lane digit estimate past the 4300-digit emission cap
    (the deterministic pre-gate — the compute-before-refuse window
    closed at the door).
    Re-run: deterministic — same operands, same trace bytes.
    Touches: stdout only.
    Provenance: Q-CALC-EXPANSION Q4 + hyoka A6 (2026-11-25): the
    complex leak refused at birth; 0^0 named (Python returns 1 — the
    engine refuses instead, the ruled semantics over the stdlib's
    convenience).
    """
    operands = _require_operands(args)
    if operands is None:
        return 1
    a, b = operands
    if a == 0 and b <= 0:
        return _refuse(
            expected="a nonzero base or a positive exponent (0^0 is indeterminate; 0^negative is 1/0)",
            found=f"a='{args.a}', b='{args.b}' — the zero-base form is mathematically impossible",
            next_action="pass a nonzero a, or b > 0 at a=0",
        )
    if a < 0 and not float(b).is_integer():
        return _refuse(
            expected="a non-negative base at a non-integer exponent (a real value exists only for a >= 0)",
            found=(
                f"a='{args.a}', b='{args.b}' — a negative base with a non-integer exponent has no real "
                "value (Python's complex result is outside the type contract)"
            ),
            next_action="pass a >= 0, or a whole exponent b",
        )
    doomed = _gate_power(args, a, b)
    if doomed is not None:
        return doomed
    return _emit("power", args, a**b)


def _cmd_factorial(args: argparse.Namespace) -> int:
    """factorial — n! in exact, arbitrary-precision int.

    Purpose: math.factorial — exact int, any n (the engine's int is
    unbounded; the 171! float boundary rides any downstream float
    conversion, never this op).
    Refuses when: n is non-numeric or non-integer (the int contract
    — '5.0' refuses), or n < 0; the result's digit estimate past the
    4300-digit emission cap (the deterministic pre-gate — the
    compute-before-refuse window closed at the door).
    Re-run: deterministic — same n, same trace bytes.
    Touches: stdout only.
    Provenance: Q-CALC-EXPANSION Q4 (the collaborator's ruling,
    2026-11-25).
    """
    n = _require_int("n", str(args.n))
    if n is None:
        return 1
    if n < 0:
        return _refuse(
            expected="a non-negative integer n (no negative factorial exists)",
            found=f"n='{args.n}' — the factorial of a negative count is undefined",
            next_action="pass n >= 0",
        )
    doomed = _gate_factorial(args, n)
    if doomed is not None:
        return doomed
    return _emit("factorial", args, math.factorial(n))


def _cmd_combination(args: argparse.Namespace) -> int:
    """combination — C(n, k) in exact int.

    Purpose: math.comb — the binomial coefficient, exact int.
    Refuses when: n or k is non-numeric or non-integer; n < 0; k < 0;
    k > n (the selection is empty — the stdlib returns 0; the engine
    refuses instead: an impossible selection is a domain error,
    never a silent zero); the result's digit estimate past the
    4300-digit emission cap (the deterministic pre-gate — the
    compute-before-refuse window closed at the door).
    Re-run: deterministic — same n, k — same trace bytes.
    Touches: stdout only.
    Provenance: Q-CALC-EXPANSION Q4 + keisan's pricing (2026-11-25):
    the k>n class priced engine-side.
    """
    n = _require_int("n", str(args.n))
    if n is None:
        return 1
    k = _require_int("k", str(args.k))
    if k is None:
        return 1
    if n < 0 or k < 0:
        return _refuse(
            expected="non-negative integer counts n and k",
            found=(f"n='{args.n}', k='{args.k}' — a negative count is outside the domain"),
            next_action="pass n >= 0 and k >= 0",
        )
    if k > n:
        return _refuse(
            expected="k <= n (the selection cannot exceed the population)",
            found=(
                f"n='{args.n}', k='{args.k}' — the selection exceeds the population; "
                "the stdlib's 0 is a convenience, never the answer"
            ),
            next_action="pass k <= n (an impossible selection is a domain error, never a silent zero)",
        )
    doomed = _gate_combination(args, n, k)
    if doomed is not None:
        return doomed
    return _emit("combination", args, math.comb(n, k))


def _cmd_proportion(args: argparse.Namespace) -> int:
    """proportion — the share part/whole.

    Purpose: part / whole — the share form (a percentage is the
    proportion x 100, stepwise via multiply: two citable traces beat
    one sugar op).
    Refuses when: an operand is non-numeric, or whole = 0 (no number
    is the quotient of n / 0).
    Re-run: deterministic — same operands, same trace bytes.
    Touches: stdout only.
    Provenance: Q-CALC-EXPANSION Q4 (the collaborator's ruling,
    2026-11-25).
    """
    part = _parse_number(str(args.part))
    if part is None:
        _refuse_operand("part", str(args.part))
        return 1
    whole = _parse_number(str(args.whole))
    if whole is None:
        _refuse_operand("whole", str(args.whole))
        return 1
    if whole == 0:
        return _refuse(
            expected="a nonzero whole (a number)",
            found=(
                f"whole='{args.whole}' — division by zero is mathematically impossible; "
                "no number is the quotient of n / 0"
            ),
            next_action=(
                "pass a nonzero whole, or reformulate the derivation (the boundary is arithmetic and counting only)"
            ),
        )
    return _emit("proportion", args, part / whole)


def _cmd_mean(args: argparse.Namespace) -> int:
    """mean — the arithmetic mean of a JSON array.

    Purpose: statistics.fmean — the deterministic arithmetic mean.
    Refuses when: values is not a JSON array of finite numbers, or
    the array is empty (no mean of nothing).
    Re-run: deterministic — same values, same trace bytes.
    Touches: stdout only.
    Provenance: Q-CALC-EXPANSION Q4 (the collaborator's ruling,
    2026-11-25).
    """
    numbers = _require_numeric_array(str(args.values), "mean")
    if numbers is None:
        return 1
    return _emit("mean", args, statistics.fmean(numbers))


def _cmd_variance(args: argparse.Namespace) -> int:
    """variance — the population or sample variance of a JSON array.

    Purpose: statistics.pvariance (form=population) /
    statistics.variance (form=sample) — the deterministic dispersion.
    Refuses when: values is not a JSON array of finite numbers, or
    the array is empty; the sample form additionally at n < 2 (the
    zero-denominator class: one observation carries no dispersion);
    --form outside the legal vocabulary (population|sample).
    Re-run: deterministic — same values+form, same trace bytes.
    Touches: stdout only.
    Provenance: Q-CALC-EXPANSION Q4 (the collaborator's ruling,
    2026-11-25); RUN-0006's single vote the live n<2 trigger.
    """
    form = _require_enum(str(args.form), ("population", "sample"), "form")
    if form is None:
        return 1
    numbers = _require_numeric_array(str(args.values), "variance")
    if numbers is None:
        return 1
    if form == "population":
        return _emit("variance", args, statistics.pvariance(numbers))
    if len(numbers) < 2:
        return _refuse(
            expected=(
                "at least two observations for the sample variance "
                "(the zero-denominator class: one observation carries no dispersion)"
            ),
            found=(f"values carries {len(numbers)} element(s) at form='sample' — the sample denominator n-1 is zero"),
            next_action="pass >= 2 observations, or use --form=population",
        )
    return _emit("variance", args, statistics.variance(numbers))


def _cmd_stddev(args: argparse.Namespace) -> int:
    """stddev — the population or sample standard deviation of a JSON array.

    Purpose: statistics.pstdev (form=population) / statistics.stdev
    (form=sample) — the deterministic spread.
    Refuses when: values is not a JSON array of finite numbers, or the
    array is empty; the sample form additionally at n < 2 (the
    zero-denominator class); --form outside the legal vocabulary.
    Re-run: deterministic — same values+form, same trace bytes.
    Touches: stdout only.
    Provenance: Q-CALC-EXPANSION Q4 (the collaborator's ruling,
    2026-11-25).
    """
    form = _require_enum(str(args.form), ("population", "sample"), "form")
    if form is None:
        return 1
    numbers = _require_numeric_array(str(args.values), "stddev")
    if numbers is None:
        return 1
    if form == "population":
        return _emit("stddev", args, statistics.pstdev(numbers))
    if len(numbers) < 2:
        return _refuse(
            expected=(
                "at least two observations for the sample standard deviation "
                "(the zero-denominator class: one observation carries no spread)"
            ),
            found=(f"values carries {len(numbers)} element(s) at form='sample' — the sample denominator n-1 is zero"),
            next_action="pass >= 2 observations, or use --form=population",
        )
    return _emit("stddev", args, statistics.stdev(numbers))


def _cmd_max(args: argparse.Namespace) -> int:
    """max — the greatest element of a JSON array.

    Purpose: max() — the deterministic maximum.
    Refuses when: values is not a JSON array of finite numbers, or the
    array is empty (the max of nothing is undefined).
    Re-run: deterministic — same values, same trace bytes.
    Touches: stdout only.
    Provenance: Q-CALC-EXPANSION Q4 (the collaborator's ruling,
    2026-11-25).
    """
    numbers = _require_numeric_array(str(args.values), "max")
    if numbers is None:
        return 1
    return _emit("max", args, max(numbers))


def _cmd_min(args: argparse.Namespace) -> int:
    """min — the least element of a JSON array.

    Purpose: min() — the deterministic minimum.
    Refuses when: values is not a JSON array of finite numbers, or the
    array is empty (the min of nothing is undefined).
    Re-run: deterministic — same values, same trace bytes.
    Touches: stdout only.
    Provenance: Q-CALC-EXPANSION Q4 (the collaborator's ruling,
    2026-11-25).
    """
    numbers = _require_numeric_array(str(args.values), "min")
    if numbers is None:
        return 1
    return _emit("min", args, min(numbers))


def _cmd_median(args: argparse.Namespace) -> int:
    """median — the middle value of a JSON array.

    Purpose: statistics.median — the deterministic median (the mean
    of the two middle elements at even n).
    Refuses when: values is not a JSON array of finite numbers, or the
    array is empty (the median of nothing is undefined).
    Re-run: deterministic — same values, same trace bytes.
    Touches: stdout only.
    Provenance: Q-CALC-EXPANSION Q4 (the collaborator's ruling,
    2026-11-25).
    """
    numbers = _require_numeric_array(str(args.values), "median")
    if numbers is None:
        return 1
    return _emit("median", args, statistics.median(numbers))


def _cmd_quantile(args: argparse.Namespace) -> int:
    """quantile — the p-quantile by fixed (n-1)-based linear interpolation.

    Purpose: the p-quantile of the sorted array at the (n-1) method —
    pos = p * (n - 1); a whole position returns the element; the
    fractional position interpolates linearly between neighbors. THE
    METHOD IS FIXED AND NAMED HERE (determinism demands one method,
    never a flag); n = 1 is legal (the single element at any p).
    Refuses when: values is not a JSON array of finite numbers, or
    the array is empty; p is non-numeric or outside [0, 1].
    Re-run: deterministic — same values+p, same trace bytes.
    Touches: stdout only.
    Provenance: Q-CALC-EXPANSION Q4 + keisan's pricing (2026-11-25):
    no stdlib backing — the interpolation is engine-owned; the KAT the
    only guard.
    """
    numbers = _require_numeric_array(str(args.values), "quantile")
    if numbers is None:
        return 1
    p = _parse_number(str(args.p))
    if p is None:
        _refuse_operand("p", str(args.p))
        return 1
    if p < 0 or p > 1:
        return _refuse(
            expected=("p as a quantile position in [0, 1] (the 0-quantile is the minimum, the 1-quantile the maximum)"),
            found=f"p='{args.p}' — outside [0, 1]",
            next_action="pass p in [0, 1]",
        )
    ordered = sorted(numbers)
    position = p * (len(ordered) - 1)
    lower = int(position)
    if lower == len(ordered) - 1:
        return _emit("quantile", args, ordered[lower])
    fraction = position - lower
    return _emit("quantile", args, ordered[lower] + fraction * (ordered[lower + 1] - ordered[lower]))


def _cmd_wilson(args: argparse.Namespace) -> int:
    """wilson — the Wilson score interval of k successes in n trials at z.

    Purpose: the score interval [lo, hi] — phat = k/n; d = 1 + z^2/n;
    center = (phat + z^2/(2n))/d; half = z*sqrt(phat(1-phat)/n +
    z^2/(4n^2))/d — the deterministic bound pair (the COMPOSITE
    ruled in at Q2: the interior is where transcription errors enter).
    Refuses when: k or n is non-integer (the int contract); k < 0;
    n <= 0; k > n; z is non-numeric or z <= 0.
    Re-run: deterministic — same k+n+z, same trace bytes.
    Touches: stdout only.
    Provenance: Q-CALC-EXPANSION Q2 (the collaborator's ruling,
    2026-11-25); the result rides the pair form (Q1's multi-value).
    """
    k = _require_int("k", str(args.k))
    if k is None:
        return 1
    n = _require_int("n", str(args.n))
    if n is None:
        return 1
    z = _parse_number(str(args.z))
    if z is None:
        _refuse_operand("z", str(args.z))
        return 1
    if k < 0 or n <= 0 or k > n or z <= 0:
        return _refuse(
            expected="integers k in [0, n] and n >= 1, and a positive z (a number)",
            found=(f"k='{args.k}', n='{args.n}', z='{args.z}' — outside the Wilson domain"),
            next_action="pass 0 <= k <= n, n >= 1, and z > 0",
        )
    phat = k / n
    d = 1 + z * z / n
    center = (phat + z * z / (2 * n)) / d
    half = z * math.sqrt(phat * (1 - phat) / n + z * z / (4 * n * n)) / d
    return _emit_pair("wilson", args, (center - half, center + half))


def _cmd_binom_test(args: argparse.Namespace) -> int:
    """binom-test — the exact binomial tail probability of k in n at p.

    Purpose: P(X >= k | n, p) one-sided; two-sided = the likelihood
    method — the sum of P(X = j) over ALL j with P(X = j) <= P(X =
    k), capped at 1 (the exact two-sided standard; the old doubling
    2*min(upper, lower) gone at 0.2.0 — the anticonservative class
    dead). At p = 0.5 the probabilities run in EXACT
    arbitrary-precision ints (the set {j : C(n, j) <= C(n, k)}
    summed; the final division the only float — provably the
    doubling's equal at every k, the center overcount gone); at
    general p in float terms (each term <= 1; tail underflow
    contributes 0).
    Refuses when: k or n is non-integer; k < 0; n < 0; k > n; p is
    non-numeric or outside [0, 1]; sided outside {two, one}; the
    exact-int lane's n past the compute-cost ceiling (the pre-gate:
    the walk n+1 terms, each a comb up to ~0.3*n digits — the
    k=0/n=10^7 class never entering the loop); the general-p
    conversion overflows (the large-m boundary — the log-space lane
    is the honest route there).
    Re-run: deterministic — same k+n+p+sided, same trace bytes.
    Touches: stdout only.
    Provenance: Q-CALC-EXPANSION Q2 (the collaborator's ruling,
    2026-11-25) — the COMPOSITE ruled in (the sign test, the power
    ladder, the class bars); the genesis sitting's ruling
    (2026-11-29, amendment #3 — the likelihood standard at 0.2.0:
    the doubling gone, the anticonservative class dead, the
    pre-gate priced).
    """
    k = _require_int("k", str(args.k))
    if k is None:
        return 1
    n = _require_int("n", str(args.n))
    if n is None:
        return 1
    p = _parse_number(str(args.p))
    if p is None:
        _refuse_operand("p", str(args.p))
        return 1
    sided = _require_enum(str(args.sided), ("two", "one"), "sided")
    if sided is None:
        return 1
    if k < 0 or n < 0 or k > n or p < 0 or p > 1:
        return _refuse(
            expected="integers k in [0, n] and n >= 0, and p in [0, 1]",
            found=(f"k='{args.k}', n='{args.n}', p='{args.p}' — outside the binomial domain"),
            next_action="pass 0 <= k <= n, n >= 0, and p in [0, 1]",
        )
    if p == 0.5:
        doomed = _gate_binom_test(args, n)
        if doomed is not None:
            return doomed
        if sided == "one":
            upper = sum(math.comb(n, j) for j in range(k, n + 1))
            return _emit("binom-test", args, upper / (2**n))
        weights = [math.comb(n, j) for j in range(n + 1)]
        qualifying = sum(w for w in weights if w <= weights[k])
        return _emit("binom-test", args, min(1.0, qualifying / (2**n)))
    if sided == "one":
        try:
            upper = sum(math.comb(n, j) * p**j * (1 - p) ** (n - j) for j in range(k, n + 1))
        except OverflowError:
            return _refuse(
                expected="a representable exact-int tail (the general-p float terms fit float64)",
                found=(f"n='{args.n}' — the binomial coefficients overflow float64 at general p"),
                next_action="the log-space lane is the large-m route (log-combination + log-beta)",
            )
        return _emit("binom-test", args, upper)
    try:
        pmf = [math.comb(n, j) * p**j * (1 - p) ** (n - j) for j in range(n + 1)]
    except OverflowError:
        return _refuse(
            expected="a representable exact-int tail (the general-p float terms fit float64)",
            found=(f"n='{args.n}' — the binomial coefficients overflow float64 at general p"),
            next_action="the log-space lane is the large-m route (log-combination + log-beta)",
        )
    qualifying = sum(m for m in pmf if m <= pmf[k])
    return _emit("binom-test", args, min(1.0, qualifying))


def _emit_list(op: str, args: argparse.Namespace, values: list[object]) -> int:
    """Print the list trace line on stdout — the structural result form.

    Purpose: one JSON object per run — {"op","args","result"} — the
    result an ARRAY of arbitrary JSON values (shuffle's permutation,
    find-peaks' indices: the structural class, never the numeric — no
    coercion, the values as-is), compact and timestamp-free.
    Refuses when: never on shape — the emission is structural.
    Re-run: deterministic — same inputs, same trace bytes.
    Touches: stdout only.
    Provenance: Q-CALC-EXPANSION Q1/Q4 (the collaborator's ruling,
    2026-11-25).
    """
    raw_args = {key: value for key, value in vars(args).items() if key not in ("handler", "subcommand")}
    try:
        print(json.dumps({"op": op, "args": raw_args, "result": values}))
    except (ValueError, OverflowError) as exc:
        return _refuse(
            expected=(
                "a result within the representable emission range (the 4300-digit cap and the int64 argument bounds)"
            ),
            found=str(exc),
            next_action="the log-space lane (log-factorial/log-combination) or the smaller argument",
        )
    return 0


def _cmd_normal_cdf(args: argparse.Namespace) -> int:
    """normal-cdf — the standard normal CDF at x.

    Purpose: statistics.NormalDist().cdf — Phi(x), deterministic.
    Refuses when: x is non-numeric (the function is total: no domain
    refusals).
    Re-run: deterministic — same x, same trace bytes.
    Touches: stdout only.
    Provenance: Q-CALC-EXPANSION Q4 (the collaborator's ruling,
    2026-11-25).
    """
    x = _parse_number(str(args.x))
    if x is None:
        _refuse_operand("x", str(args.x))
        return 1
    return _emit("normal-cdf", args, statistics.NormalDist().cdf(x))


def _cmd_normal_ppf(args: argparse.Namespace) -> int:
    """normal-ppf — the standard normal inverse CDF at q.

    Purpose: statistics.NormalDist().inv_cdf — Phi^-1(q), the
    threshold-constant source (1.96 at q=0.975).
    Refuses when: q is non-numeric or outside the open interval
    (0, 1) — at 0 or 1 the inverse is -/+ infinity, outside the
    representable contract.
    Re-run: deterministic — same q, same trace bytes.
    Touches: stdout only.
    Provenance: Q-CALC-EXPANSION Q4 (the collaborator's ruling,
    2026-11-25).
    """
    q = _parse_number(str(args.q))
    if q is None:
        _refuse_operand("q", str(args.q))
        return 1
    if q <= 0 or q >= 1:
        return _refuse(
            expected="q as a probability strictly inside (0, 1)",
            found=f"q='{args.q}' — at 0 or 1 the inverse CDF is infinite, outside the range",
            next_action="pass q strictly inside (0, 1)",
        )
    return _emit("normal-ppf", args, statistics.NormalDist().inv_cdf(q))


def _cmd_log(args: argparse.Namespace) -> int:
    """log — the natural logarithm of a.

    Purpose: math.log — ln(a), the log-space front door (any base
    stepwise: log(a)/log(b)).
    Refuses when: a is non-numeric or a <= 0 (the log domain).
    Re-run: deterministic — same a, same trace bytes.
    Touches: stdout only.
    Provenance: Q-CALC-EXPANSION Q4 (the collaborator's ruling,
    2026-11-25 — Tier 2, the measurement diet).
    """
    a = _parse_number(str(args.a))
    if a is None:
        _refuse_operand("a", str(args.a))
        return 1
    if a <= 0:
        return _refuse(
            expected="a positive a (the logarithm's domain)",
            found=f"a='{args.a}' — the log of a non-positive number is undefined",
            next_action="pass a > 0",
        )
    return _emit("log", args, math.log(a))


def _cmd_exp(args: argparse.Namespace) -> int:
    """exp — e raised to a.

    Purpose: math.exp — e^a, the log-space chains' return step.
    Refuses when: a is non-numeric, or the result unrepresentable
    (the inf guard: e^710 overflows float64 — the range refusal).
    Re-run: deterministic — same a, same trace bytes.
    Touches: stdout only.
    Provenance: Q-CALC-EXPANSION Q4 (the collaborator's ruling,
    2026-11-25).
    """
    a = _parse_number(str(args.a))
    if a is None:
        _refuse_operand("a", str(args.a))
        return 1
    try:
        result = math.exp(a)
    except OverflowError:
        return _refuse(
            expected="a representable result (a number the engine can print)",
            found=(f"a='{args.a}' — e^a overflows float64 (the representable range)"),
            next_action="rescale the exponent, or route the chain through the log-space lane",
        )
    return _emit("exp", args, result)


def _cmd_log_factorial(args: argparse.Namespace) -> int:
    """log-factorial — the natural log of n!.

    Purpose: math.lgamma(n + 1) — ln(n!), the large-m route past the
    171! float boundary (the boundary rides the conversion, never
    this op).
    Refuses when: n is non-numeric or non-integer, or n < 0.
    Re-run: deterministic — same n, same trace bytes.
    Touches: stdout only.
    Provenance: Q-CALC-EXPANSION Q4 (the collaborator's ruling,
    2026-11-25).
    """
    n = _require_int("n", str(args.n))
    if n is None:
        return 1
    if n < 0:
        return _refuse(
            expected="a non-negative integer n (no negative factorial exists)",
            found=f"n='{args.n}' — the log-factorial of a negative count is undefined",
            next_action="pass n >= 0",
        )
    return _emit("log-factorial", args, math.lgamma(n + 1))


def _cmd_log_combination(args: argparse.Namespace) -> int:
    """log-combination — the natural log of C(n, k).

    Purpose: lgamma(n+1) - lgamma(k+1) - lgamma(n-k+1) — ln C(n,k),
    the far-ladder route (the combination's domain, log-carried).
    Refuses when: n or k is non-integer; n < 0; k < 0; k > n (the
    combination domain held at the log tier).
    Re-run: deterministic — same n+k, same trace bytes.
    Touches: stdout only.
    Provenance: Q-CALC-EXPANSION Q4 (the collaborator's ruling,
    2026-11-25).
    """
    n = _require_int("n", str(args.n))
    if n is None:
        return 1
    k = _require_int("k", str(args.k))
    if k is None:
        return 1
    if n < 0 or k < 0 or k > n:
        return _refuse(
            expected="integers with 0 <= k <= n (the combination domain)",
            found=(f"n='{args.n}', k='{args.k}' — outside the combination domain"),
            next_action="pass 0 <= k <= n",
        )
    return _emit("log-combination", args, math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1))


def _cmd_log_beta(args: argparse.Namespace) -> int:
    """log-beta — the natural log of the Beta function B(a, b).

    Purpose: lgamma(a) + lgamma(b) - lgamma(a + b) — ln B(a,b), the
    Bayes-factor chain's core term.
    Refuses when: a or b is non-numeric or non-positive (the Beta
    domain).
    Re-run: deterministic — same a+b, same trace bytes.
    Touches: stdout only.
    Provenance: Q-CALC-EXPANSION Q4 (the collaborator's ruling,
    2026-11-25).
    """
    a = _parse_number(str(args.a))
    if a is None:
        _refuse_operand("a", str(args.a))
        return 1
    b = _parse_number(str(args.b))
    if b is None:
        _refuse_operand("b", str(args.b))
        return 1
    if a <= 0 or b <= 0:
        return _refuse(
            expected="positive a and b (the Beta function's domain)",
            found=(f"a='{args.a}', b='{args.b}' — the Beta of a non-positive argument is undefined"),
            next_action="pass a > 0 and b > 0",
        )
    return _emit("log-beta", args, math.lgamma(a) + math.lgamma(b) - math.lgamma(a + b))


def _cmd_chisquare(args: argparse.Namespace) -> int:
    """chisquare — the goodness-of-fit statistic of observed vs expected.

    Purpose: chi^2 = sum((O - E)^2 / E) over the paired cells, with
    df = len - 1 — the pair result [statistic, df] (the multi-value
    form). The p-VALUE at df > 1 is NOT stdlib-carried (the honest
    limit): the op emits the statistic; the df=1 p composes stepwise
    (sqrt -> normal-cdf -> complement -> x2); df > 1 rides the ruled
    critical-value table, never a silent approximation.
    Refuses when: observed or expected is not a JSON array of finite
    numbers, or an array is empty; the lengths differ; any expected
    cell is <= 0.
    Re-run: deterministic — same arrays, same trace bytes.
    Touches: stdout only.
    Provenance: Q-CALC-EXPANSION Q4 (the collaborator's ruling,
    2026-11-25); the class-balance consumers.
    """
    observed = _require_numeric_array(str(args.observed), "chisquare")
    if observed is None:
        return 1
    expected = _require_numeric_array(str(args.expected), "chisquare")
    if expected is None:
        return 1
    if len(observed) != len(expected):
        return _refuse(
            expected="observed and expected as equal-length arrays",
            found=(f"observed carries {len(observed)} cells, expected {len(expected)} — the lengths differ"),
            next_action="pass equal-length arrays",
        )
    if any(cell <= 0 for cell in expected):
        return _refuse(
            expected="expected cells all positive (the statistic divides by E)",
            found="an expected cell is <= 0 — the statistic is undefined there",
            next_action="pass expected cells all > 0",
        )
    statistic = sum((o - e) ** 2 / e for o, e in zip(observed, expected, strict=True))
    return _emit_pair("chisquare", args, (statistic, float(len(observed) - 1)))


def _cmd_shuffle(args: argparse.Namespace) -> int:
    """shuffle — the deterministic permutation of a JSON array under a seed.

    Purpose: random.Random(seed).shuffle — the seeded permutation
    (the S311 ruled seam precedent: the seeded simulation,
    stdlib-reproducible; the seed IS the input — same seed, same
    permutation, process- and PYTHONHASHSEED-independent). THE SEED
    IS REQUIRED (determinism demands the operand — the one place
    entropy could creep, foreclosed by construction). The values are
    STRUCTURAL (any JSON elements — the presentation-draw class);
    the result is the permuted array (the list form).
    Refuses when: values is not a JSON array or is empty; the seed
    is non-integer (refused at THIS door — the teaching block the single
    print, the derive-seed route named: the tool's own law); an int-shaped
    seed past the 4300-digit literal cap (the parse layer's cap block the
    single print — the already-refused shape short-circuits silent, never
    the double).
    Re-run: deterministic — same values+seed, same trace bytes.
    Touches: stdout only.
    Provenance: Q-CALC-EXPANSION Q4 + the purity ruling (2026-11-25):
    the explicit-seed law; NO RNG-without-seed op exists anywhere in
    the engine.
    """
    values = _require_array(str(args.values))
    if values is None:
        return 1
    if not values:
        return _refuse(
            expected="a non-empty JSON array (the shuffle of nothing is the empty list)",
            found=f"values='{args.values}' — an empty array",
            next_action="pass a non-empty JSON array",
        )
    # The shape pre-check — the non-integer seed refused at THIS door (the
    # teaching block the single print); the int-shaped class rides _require_int
    # (its cap block the single print, the short-circuit below silent).
    if not _INT_RE.fullmatch(str(args.seed).strip()):
        return _refuse(
            expected=(
                "seed as an integer (as a string) — the seed is REQUIRED: determinism "
                "demands the operand (the one place entropy could creep, foreclosed "
                "by construction; the same seed always yields the same permutation)"
            ),
            found=f"seed='{args.seed}' — not an integer",
            next_action=(
                "pass an explicit integer seed — or derive one from any handle "
                "(a run_id, a sitting's name) via derive-seed, then pass it here"
            ),
        )
    seed = _require_int("seed", str(args.seed))
    if seed is None:
        return 1
    permutation = list(values)
    random.Random(seed).shuffle(permutation)
    return _emit_list("shuffle", args, permutation)


def _cmd_derive_seed(args: argparse.Namespace) -> int:
    """derive-seed — the stable integer seed derived from a text handle.

    Purpose: the blake2b digest of the text (first 8 bytes,
    big-endian) as an integer — prioritree's own derive_seed form
    (scheduler.py: the run_id -> seed mapping), tool-carried so a
    seed never enters a report as a bare prose constant.
    Refuses when: never on domain (a pure function of its text
    argument — the string exemption, total).
    Re-run: deterministic — same text, same trace bytes.
    Touches: stdout only.
    Provenance: Q-CALC-EXPANSION Q4 (the collaborator's ruling,
    2026-11-25); the replay story citable as a trace.
    """
    digest = hashlib.blake2b(str(args.text).encode("utf-8")).digest()[:8]
    return _emit("derive-seed", args, int.from_bytes(digest, "big"))


def _cmd_find_peaks(args: argparse.Namespace) -> int:
    """find-peaks — the interior local maxima of a JSON array of numbers.

    Purpose: strict interior peaks — an index i (1 <= i <= n-2) with
    values[i] > values[i-1] AND values[i] > values[i+1]; pure
    comparison, ZERO new primitives; the emission the indices list
    (the list form, _emit_list). THE METHOD FIXED: strict inequality —
    a plateau is never a peak; the endpoints excluded — a peak needs
    both neighbors; a monotone array at n >= 3 returns the empty
    list, the well-defined empty answer, never a refusal.
    Refuses when: values is not a JSON array, is empty, or carries a
    non-finite or non-number element (the array and finiteness
    contracts, _require_numeric_array's existing doctrine); the array
    is shorter than three — no interior index can exist.
    Re-run: deterministic — same values, same trace bytes.
    Touches: stdout only.
    Provenance: the 0.4.0 inclusion ruling (2026-12-14) — the
    hidden-power article's find_peaks, priced and dispositioned first
    of the three inclusions (find-peaks -> bootstrap -> sobol); the
    contract keikaku's composition, the name Q-op-name-form's ruling
    (the engine's hyphen convention).
    """
    values = _require_numeric_array(str(args.values), "find-peaks")
    if values is None:
        return 1
    if len(values) < 3:
        return _refuse(
            expected=(
                "a JSON array of at least three numbers (an interior index exists only at n >= 3 — "
                "no peak can exist in a shorter array)"
            ),
            found=(
                f"values='{args.values}' — an array of length {len(values)}, shorter than three "
                "(no interior index can exist)"
            ),
            next_action=(
                "pass a JSON array of at least three numbers — a peak needs both neighbors "
                "(the endpoints are never peaks)"
            ),
        )
    peaks: list[object] = []
    for i in range(1, len(values) - 1):
        if values[i] > values[i - 1] and values[i] > values[i + 1]:
            peaks.append(i)
    return _emit_list("find-peaks", args, peaks)


def _quantile_at(ordered: list[int | float], position: float) -> int | float:
    """Quantile-at — the ordered array's value at a fractional position, by the (n-1) method.

    Purpose: the order-statistic interpolation the quantile op fixed
    (pos = p * (n - 1); a whole position returns the element; the
    fractional position interpolates linearly between the neighbors)
    carried as the percentile CI's bound step — the position
    generalized to any point in [0, len - 1]. THE METHOD FIXED
    (determinism demands one method, never a flag).
    Refuses when: never — a pure interpolation; the caller owns the
    position's domain.
    Re-run: deterministic — same ordered + position, same value.
    Touches: nothing — a pure function.
    Provenance: the 0.4.0 bootstrap inclusion (2026-12-14) — the
    quantile op's own method, named as the CI's interpolation law.
    """
    lower = int(position)
    if lower == len(ordered) - 1:
        return ordered[lower]
    fraction = position - lower
    return ordered[lower] + fraction * (ordered[lower + 1] - ordered[lower])


def _cmd_bootstrap(args: argparse.Namespace) -> int:
    """bootstrap — the seeded percentile confidence interval of a carried statistic.

    Purpose: the nonparametric bootstrap — B resamples of the data, each
    n draws WITH replacement from random.Random(seed)'s stream (the
    S311 ruled seam shuffle rides: the seed REQUIRED by law, no
    RNG-without-seed op; the resample stream a pure function of the
    seed), each resample's statistic computed by the SAME stdlib call
    the standalone op fires (statistics.fmean at mean,
    statistics.median at median — same bytes by construction); the
    result the PERCENTILE CI [lo, hi] at the caller's level — the
    ((1-level)/2)- and ((1+level)/2)-quantiles of the B resample
    statistics by the (n-1)-based linear interpolation the quantile op
    fixed. THE METHOD FIXED: the with-replacement n-draw resample; the
    order-statistic interpolation; the level the caller's operand (the
    conventional 0.95, never a default). BCa PARKED at its named trigger
    — the lopsided-data correction a later rider on this sampler, never
    this increment.
    Refuses when: values is not a JSON array of finite numbers, is
    empty, or carries a single observation (the degenerate class: one
    observation's every resample is itself — the interval carries no
    information); statistic outside the legal vocabulary (mean |
    median); B non-integer or <= 0 (a positive resample count); level
    non-numeric or outside (0, 1) (at 0 the interval degenerates to a
    point, at 1 the certainty claim an empirical resample distribution
    cannot make); the seed non-integer (the teaching block, shuffle's
    own door — the derive-seed route named); the work bound B*n past
    the compute-cost ceiling (the pre-gate: the memory-DoS class,
    refused BEFORE the first draw).
    Re-run: deterministic — same values + statistic + B + level + seed,
    same trace bytes.
    Touches: stdout only.
    Provenance: the 0.4.0 inclusion ruling (2026-12-14) — the
    hidden-power article's bootstrap, priced and dispositioned second of
    the three inclusions (find-peaks -> bootstrap -> sobol); the
    contract keikaku's composition (the trace line the full experiment
    recipe: values, statistic, B, level, seed); the sampler the stack
    point for BCa and the future distribution-draw lane.
    """
    statistic = _require_enum(str(args.statistic), ("mean", "median"), "statistic")
    if statistic is None:
        return 1
    values = _require_numeric_array(str(args.values), "bootstrap")
    if values is None:
        return 1
    if len(values) < 2:
        return _refuse(
            expected=(
                "a JSON array of at least two observations (a single observation's "
                "bootstrap is degenerate: every resample is itself, the interval "
                "carries no information)"
            ),
            found=(
                f"values='{args.values}' — carries {len(values)} element(s); the "
                "resample of one observation is the observation itself"
            ),
            next_action="pass at least two observations (resampling needs a choice to make)",
        )
    resamples = _require_int("B", str(args.B))
    if resamples is None:
        return 1
    if resamples <= 0:
        return _refuse(
            expected="a positive integer resample count B (the interval is an order statistic of B resamples)",
            found=(
                f"B='{args.B}' — a non-positive resample count; no resamples means "
                "no distribution to take quantiles of"
            ),
            next_action="pass B >= 1 — the conventional 1000+ (the article's own scale B=2000)",
        )
    level = _parse_number(str(args.level))
    if level is None:
        _refuse_operand("level", str(args.level))
        return 1
    if level <= 0 or level >= 1:
        return _refuse(
            expected="level as a confidence level strictly inside (0, 1) (the conventional 0.95)",
            found=(
                f"level='{args.level}' — at 0 the interval degenerates to a point, at 1 the "
                "certainty claim an empirical resample distribution cannot make"
            ),
            next_action="pass level strictly inside (0, 1) — the conventional 0.95",
        )
    # The shape pre-check — the non-integer seed refused at THIS door (the
    # teaching block the single print); the int-shaped class rides _require_int
    # (its cap block the single print, the short-circuit below silent).
    if not _INT_RE.fullmatch(str(args.seed).strip()):
        return _refuse(
            expected=(
                "seed as an integer (as a string) — the seed is REQUIRED: determinism "
                "demands the operand (the one place entropy could creep, foreclosed "
                "by construction; the same seed always yields the same resamples)"
            ),
            found=f"seed='{args.seed}' — not an integer",
            next_action=(
                "pass an explicit integer seed — or derive one from any handle "
                "(a run_id, a sitting's name) via derive-seed, then pass it here"
            ),
        )
    seed = _require_int("seed", str(args.seed))
    if seed is None:
        return 1
    doomed = _gate_bootstrap(args, resamples, len(values))
    if doomed is not None:
        return doomed
    rng = random.Random(seed)
    resample_stats: list[int | float] = []
    for _ in range(resamples):
        resample = rng.choices(values, k=len(values))
        if statistic == "mean":
            resample_stats.append(statistics.fmean(resample))
        else:
            resample_stats.append(statistics.median(resample))
    resample_stats.sort()
    span = len(resample_stats) - 1
    lo = _quantile_at(resample_stats, ((1 - level) / 2) * span)
    hi = _quantile_at(resample_stats, ((1 + level) / 2) * span)
    return _emit_pair("bootstrap", args, (float(lo), float(hi)))


def _cmd_sobol(args: argparse.Namespace) -> int:
    """sobol — the deterministic low-discrepancy sequence (the Sobol points, 1 through 8 dimensions).

    Purpose: the engine's first VALUE-GENERATING op — the unscrambled
    Sobol sequence's first count points in dimensions dimensions, each
    point a d-tuple row of coordinates in [0, 1): pure integer/bitwise
    arithmetic (the Gray-code ordering G(n) = n ^ (n >> 1), the
    radical-inverse base-2 emission), ZERO ENTROPY — no seed, no
    scramble, the index the only driver; every coordinate a dyadic
    rational x/2^30 — an integer numerator over an exact power-of-two
    denominator, EXACT in binary floating point, platform-stable bytes
    by construction (the first point the zero vector, its integral
    floats coerced per the render law). THE METHOD FIXED: the classic
    Bratley-Fox direction numbers (d <= 8, the published literals as
    data) extended by the XOR recurrence, the direct Gray-code form —
    each coordinate the XOR of G(n)'s set-bit direction columns, scaled
    by 2^-30; the unscrambled lane, never the scramble.
    Refuses when: dimensions non-integer, < 1, or > 8 (the classic
    table's extent — the d-ceiling named); count non-integer or <= 0 (a
    positive point count); the work bound count*dimensions past the
    compute-cost ceiling (the pre-gate, refused BEFORE the first
    point).
    Re-run: deterministic — same dimensions + count, the same trace
    bytes (no entropy axis at all — the purest determinism in the
    engine).
    Touches: stdout only.
    Provenance: the 0.4.0 inclusion ruling (2026-12-14) — the hidden-power
    article's sobol, priced and dispositioned third of the three
    inclusions (find-peaks -> bootstrap -> sobol); the construction
    grounded at the sobol-prior-art store (the verified brief — the
    corpus quarantined, every value verified before the design cited
    it); the engine's first value-GENERATING op.
    """
    dimensions = _require_int("dimensions", str(args.dimensions))
    if dimensions is None:
        return 1
    if dimensions < 1:
        return _refuse(
            expected="a dimension count from 1 through 8 (the classic direction table's extent)",
            found=(
                f"dimensions='{args.dimensions}' — a non-positive dimension count; "
                "no sequence exists below one dimension"
            ),
            next_action="pass dimensions from 1 through 8 — the classic Bratley-Fox table's extent",
        )
    if dimensions > 8:
        return _refuse(
            expected=(
                "a dimension count from 1 through 8 — the classic Bratley-Fox direction "
                "table ships as data at exactly this extent (the d-ceiling)"
            ),
            found=(
                f"dimensions='{args.dimensions}' — past the table's 8 dimensions; the "
                "engine's table ends at the classic lane, the wider Joe-Kuo lane never this engine's"
            ),
            next_action="pass dimensions from 1 through 8, or compose the surplus dimensions from a second run",
        )
    count = _require_int("count", str(args.count))
    if count is None:
        return 1
    if count <= 0:
        return _refuse(
            expected="a positive integer point count (the sequence's first count points)",
            found=(
                f"count='{args.count}' — a non-positive point count; no points, "
                "no sequence"
            ),
            next_action=(
                "pass count >= 1 — the first point is the zero vector, the fill rides "
                "the first thousands of points"
            ),
        )
    gated = _gate_sobol(args, count, dimensions)
    if gated is not None:
        return gated
    directions = _sobol_directions(dimensions)
    points: list[object] = []
    for n in range(count):
        gray = n ^ (n >> 1)
        row: list[object] = []
        for i in range(dimensions):
            acc = 0
            bits = gray
            column = 0
            while bits:
                if bits & 1:
                    acc ^= directions[i][column]
                bits >>= 1
                column += 1
            row.append(_coerce_result(acc * _SOBOL_RECIPD))
        points.append(row)
    return _emit_list("sobol", args, points)


def _cmd_cubic_spline(args: argparse.Namespace) -> int:
    """cubic-spline — the natural cubic spline's value at a query point.

    Purpose: the natural cubic spline interpolating the knots (xs, ys),
    evaluated at the query point at — the sub-sample interpolation
    composing ON find-peaks (the peak's between-samples shape:
    find-peaks names the sample index, the spline prices the value
    between the samples). THE METHOD FIXED: the natural spline — the
    second derivative ZERO at both end knots (the natural boundary, no
    knob, never clamped, never not-a-knot); the interior system
    M[i-1] + 4*M[i] + M[i+1] = (6/h^2)*(y[i-1] - 2*y[i] + y[i+1])
    solved by the Thomas algorithm's scalar passes over the diagonals
    (forward elimination, back substitution — one-dimensional lists
    only, NO matrix type, zero-dependency); the evaluation the
    second-derivative form at t = (at - xs[i]) / h — pure +,-,*,/
    arithmetic through the whole chain (the cubic terms as repeated
    multiplication, u*u*u and t*t*t — no power operator, no libm
    transcendental, no entropy, no seed: platform-stable bytes by
    construction). The query at an exact knot returns the knot's value
    within the representable scale bands (the identity case); at
    either boundary, its knot's. The degraded bands refuse at
    emission instead — the tiny-scale band (h*h representable —
    normal or subnormal — but 6/h*h past the finite range) and the
    data-scale band (the second-difference's scale past the finite
    range mid-solve, e.g. xs=[0,1e-100,2e-100], ys=[0,1e200,0])
    land the representable-range refusal — the honest degraded
    lane, the knot's y never silently mangled in the trace.
    Refuses when: xs or ys is not a JSON array of finite numbers, or
    is empty (the array contract's existing doctrine); the lengths
    mismatch (the knots are pairs); the arrays carry fewer than three
    knots (a two-knot spline is the straight line — refused, never
    served under the cubic name); the knots are not strictly
    increasing (a duplicate or decreasing knot carries no segment);
    the adjacent spacing is not EXACTLY uniform (the exact-compare
    law: a tolerance would be a knob; the decimal grid [0, 0.1, 0.2,
    0.3] is not exactly spaced in float and refuses — pass dyadic
    spacing, integer indices the canonical form); the spacing's
    square outside the representable range (h*h zero by underflow or
    infinite by overflow — the scale degenerate: the system divides
    by h*h); the query is outside the knot range (the spline
    interpolates, never extrapolates); at is not a number.
    Re-run: deterministic — the same inputs yield the same trace
    bytes.
    Touches: stdout only.
    Provenance: the 0.5.0 deepening ruling (2026-12-17) — the parked
    CubicSpline candidate's satisfaction at its fired trigger (the
    0.4.0 arc landed, the interpolation story ruled the next
    deepening), composing ON the landed find-peaks op; the name
    Q-op-name-form's ruling (the engine's hyphen convention; the
    CubicSpline concept the scipy lineage in the records).
    """
    xs = _require_numeric_array(str(args.xs), "cubic-spline")
    if xs is None:
        return 1
    ys = _require_numeric_array(str(args.ys), "cubic-spline")
    if ys is None:
        return 1
    if len(xs) != len(ys):
        return _refuse(
            expected="xs and ys as JSON arrays of the same length (a spline's knots are pairs)",
            found=(
                f"xs carries {len(xs)} knots and ys carries {len(ys)} values — "
                "the arrays must pair one-to-one"
            ),
            next_action="pass xs and ys of the same length (at least three pairs)",
        )
    if len(xs) < 3:
        return _refuse(
            expected=(
                "at least three knots (a natural cubic spline needs one interior knot to "
                "carry curvature)"
            ),
            found=(
                f"xs='{args.xs}' — carries {len(xs)} knots, fewer than three (a two-knot "
                "spline is the straight line, never this op's answer)"
            ),
            next_action=(
                "pass at least three knots — the straight line between two points "
                "is not this op"
            ),
        )
    for i in range(len(xs) - 1):
        if xs[i + 1] <= xs[i]:
            return _refuse(
                expected=(
                    "xs as strictly increasing knots (each knot greater than the last — "
                    "a duplicate or decreasing knot carries no segment)"
                ),
                found=(
                    f"xs='{args.xs}' — the knot at index {i + 1} does not exceed the one "
                    "before it"
                ),
                next_action="pass strictly increasing xs — sort the knots and drop duplicates first",
            )
    h = xs[1] - xs[0]
    for i in range(1, len(xs) - 1):
        if xs[i + 1] - xs[i] != h:
            return _refuse(
                expected=(
                    "xs with EXACTLY uniform adjacent spacing (every adjacent difference "
                    "equal — the exact-compare law, a tolerance would be a knob)"
                ),
                found=(
                    f"xs='{args.xs}' — the spacing at index {i + 1} differs from the first "
                    "(the exact-compare law: the decimal grid [0, 0.1, 0.2, 0.3] is not "
                    "exactly spaced in float)"
                ),
                next_action=(
                    "pass dyadic spacing — integer indices the canonical form, halves and "
                    "quarters exact — or rescale the knots to a uniform grid"
                ),
            )
    if h * h == 0.0 or not math.isfinite(h * h):
        return _refuse(
            expected=(
                "knots whose spacing scale is representable (the uniform spacing h carries "
                "h*h within the finite float range — the second-derivative system divides "
                "by h*h)"
            ),
            found=(
                f"xs='{args.xs}' — the spacing h={h} carries h*h outside the representable "
                "range (zero by underflow or infinite by overflow — the scale degenerate)"
            ),
            next_action=(
                "rescale the knots to a normal spacing (integer indices the canonical form) "
                "— the scale, not the values, is the failure"
            ),
        )
    at = _parse_number(str(args.at))
    if at is None:
        _refuse_operand("at", str(args.at))
        return 1
    if at < xs[0] or at > xs[-1]:
        return _refuse(
            expected=(
                f"at inside the knot range [{xs[0]}, {xs[-1]}] (the spline interpolates, "
                "never extrapolates)"
            ),
            found=(
                f"at='{args.at}' — outside the knot range [{xs[0]}, {xs[-1]}] (the honest "
                "boundary: the spline's segments span the knots only)"
            ),
            next_action=(
                f"query between {xs[0]} and {xs[-1]} — or extend the knots first if the "
                "outside value is wanted"
            ),
        )
    m = len(xs) - 2
    six_over_h2 = 6.0 / (h * h)
    cp: list[float] = []
    dp: list[float] = []
    for i in range(1, m + 1):
        rhs = six_over_h2 * (ys[i - 1] - 2.0 * ys[i] + ys[i + 1])
        if i == 1:
            cp.append(1.0 / 4.0)
            dp.append(rhs / 4.0)
        else:
            w = 4.0 - cp[i - 2]
            cp.append(1.0 / w if i < m else 0.0)
            dp.append((rhs - dp[i - 2]) / w)
    seconds: list[float] = [0.0] * len(xs)
    for j in range(m, 0, -1):
        seconds[j] = dp[j - 1] - cp[j - 1] * seconds[j + 1]
    i = 0
    while at > xs[i + 1]:
        i += 1
    t = (at - xs[i]) / h
    u = 1.0 - t
    value = (
        ys[i] * u
        + ys[i + 1] * t
        + (h * h / 6.0) * (seconds[i] * (u * u * u - u) + seconds[i + 1] * (t * t * t - t))
    )
    return _emit("cubic-spline", args, value)


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="kepric-calculate",
        description=(
            "pure-query arithmetic and counting (Q-CALC-1) — 34 "
            "deterministic ops (Q-CALC-1's six arithmetic and counting + "
            "Q-CALC-EXPANSION's 24: statistics, combinatorics, "
            "distribution, seeded permutation + the 0.4.0 inclusions' "
            "find-peaks, bootstrap, and sobol + the 0.5.0 deepening's "
            "cubic-spline)"
        ),
    )
    # --version at the parser's root, before the subparsers
    # (engine-patch/version-flag, 2026-11-29): the action exits 0 at the
    # parse pass — the required-subcommand check never reached; the output
    # the standard 'prog version' form, the prog the shipped console name
    # (kepric-calculate — truthed at the docstring-truthing act, 2026-11-29;
    # the birth name calculate.py the kept history at the module head).
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    subparsers = parser.add_subparsers(dest="subcommand", required=True, metavar="<subcommand>")

    for name, handler, help_text in (
        ("add", _cmd_add, "a + b — the sum of two numbers"),
        ("subtract", _cmd_subtract, "a - b — the difference of two numbers"),
        ("multiply", _cmd_multiply, "a * b — the product of two numbers"),
        ("divide", _cmd_divide, "a / b — the quotient of two numbers"),
    ):
        sub = subparsers.add_parser(name, help=help_text)
        sub.add_argument("--a", required=True, help="the first operand (a number, as a string)")
        sub.add_argument("--b", required=True, help="the second operand (a number, as a string)")
        sub.set_defaults(handler=handler)

    for name, handler, help_text in (
        ("sum", _cmd_sum, "the total of a JSON array of numbers"),
        ("count", _cmd_count, "the number of elements in a JSON array"),
    ):
        sub = subparsers.add_parser(name, help=help_text)
        sub.add_argument("--values", required=True, help="the list to aggregate (a JSON array)")
        sub.set_defaults(handler=handler)

    sub = subparsers.add_parser("sqrt", help="the principal square root of a")
    sub.add_argument("--a", required=True, help="the radicand (a number, as a string)")
    sub.set_defaults(handler=_cmd_sqrt)

    sub = subparsers.add_parser("power", help="a raised to b (b real)")
    sub.add_argument("--a", required=True, help="the base (a number, as a string)")
    sub.add_argument("--b", required=True, help="the exponent (a number, as a string)")
    sub.set_defaults(handler=_cmd_power)

    sub = subparsers.add_parser("factorial", help="n! in exact, arbitrary-precision int")
    sub.add_argument("--n", required=True, help="the count (an integer, as a string)")
    sub.set_defaults(handler=_cmd_factorial)

    sub = subparsers.add_parser("combination", help="C(n, k) in exact int")
    sub.add_argument("--n", required=True, help="the population count (an integer, as a string)")
    sub.add_argument("--k", required=True, help="the selection count (an integer, as a string)")
    sub.set_defaults(handler=_cmd_combination)

    sub = subparsers.add_parser("proportion", help="the share part/whole")
    sub.add_argument("--part", required=True, help="the part (a number, as a string)")
    sub.add_argument("--whole", required=True, help="the whole (a nonzero number, as a string)")
    sub.set_defaults(handler=_cmd_proportion)

    sub = subparsers.add_parser("mean", help="the arithmetic mean of a JSON array of finite numbers")
    sub.add_argument("--values", required=True, help="the list (a non-empty JSON array of numbers)")
    sub.set_defaults(handler=_cmd_mean)

    sub = subparsers.add_parser("variance", help="the population or sample variance of a JSON array")
    sub.add_argument("--values", required=True, help="the list (a non-empty JSON array of numbers)")
    sub.add_argument("--form", required=True, help="the form: population or sample")
    sub.set_defaults(handler=_cmd_variance)

    sub = subparsers.add_parser("stddev", help="the population or sample standard deviation of a JSON array")
    sub.add_argument("--values", required=True, help="the list (a non-empty JSON array of numbers)")
    sub.add_argument("--form", required=True, help="the form: population or sample")
    sub.set_defaults(handler=_cmd_stddev)

    sub = subparsers.add_parser("max", help="the greatest element of a JSON array of finite numbers")
    sub.add_argument("--values", required=True, help="the list (a non-empty JSON array of numbers)")
    sub.set_defaults(handler=_cmd_max)

    sub = subparsers.add_parser("min", help="the least element of a JSON array of finite numbers")
    sub.add_argument("--values", required=True, help="the list (a non-empty JSON array of numbers)")
    sub.set_defaults(handler=_cmd_min)

    sub = subparsers.add_parser("median", help="the middle value of a JSON array of finite numbers")
    sub.add_argument("--values", required=True, help="the list (a non-empty JSON array of numbers)")
    sub.set_defaults(handler=_cmd_median)

    sub = subparsers.add_parser("quantile", help="the p-quantile by fixed (n-1)-based linear interpolation")
    sub.add_argument("--values", required=True, help="the list (a non-empty JSON array of numbers)")
    sub.add_argument("--p", required=True, help="the quantile position in [0, 1] (a number, as a string)")
    sub.set_defaults(handler=_cmd_quantile)

    sub = subparsers.add_parser("wilson", help="the Wilson score interval [lo, hi] of k in n at z")
    sub.add_argument("--k", required=True, help="the success count (an integer, as a string)")
    sub.add_argument("--n", required=True, help="the trial count (an integer >= 1, as a string)")
    sub.add_argument("--z", required=True, help="the z constant (a positive number, as a string)")
    sub.set_defaults(handler=_cmd_wilson)

    sub = subparsers.add_parser("binom-test", help="the exact binomial tail p of k in n at p (one or two sided)")
    sub.add_argument("--k", required=True, help="the success count (an integer, as a string)")
    sub.add_argument("--n", required=True, help="the trial count (an integer >= 0, as a string)")
    sub.add_argument("--p", required=True, help="the null probability in [0, 1] (a number, as a string)")
    sub.add_argument("--sided", required=True, help="the sidedness: two or one")
    sub.set_defaults(handler=_cmd_binom_test)
    sub = subparsers.add_parser("normal-cdf", help="the standard normal CDF at x")
    sub.add_argument("--x", required=True, help="the point (a number, as a string)")
    sub.set_defaults(handler=_cmd_normal_cdf)

    sub = subparsers.add_parser("normal-ppf", help="the standard normal inverse CDF at q")
    sub.add_argument("--q", required=True, help="the probability strictly inside (0, 1) (a number, as a string)")
    sub.set_defaults(handler=_cmd_normal_ppf)

    sub = subparsers.add_parser("log", help="the natural logarithm of a")
    sub.add_argument("--a", required=True, help="the argument (a positive number, as a string)")
    sub.set_defaults(handler=_cmd_log)

    sub = subparsers.add_parser("exp", help="e raised to a")
    sub.add_argument("--a", required=True, help="the exponent (a number, as a string)")
    sub.set_defaults(handler=_cmd_exp)

    sub = subparsers.add_parser("log-factorial", help="the natural log of n!")
    sub.add_argument("--n", required=True, help="the count (a non-negative integer, as a string)")
    sub.set_defaults(handler=_cmd_log_factorial)

    sub = subparsers.add_parser("log-combination", help="the natural log of C(n, k)")
    sub.add_argument("--n", required=True, help="the population count (an integer, as a string)")
    sub.add_argument("--k", required=True, help="the selection count (an integer, as a string)")
    sub.set_defaults(handler=_cmd_log_combination)

    sub = subparsers.add_parser("log-beta", help="the natural log of the Beta function B(a, b)")
    sub.add_argument("--a", required=True, help="the first shape (a positive number, as a string)")
    sub.add_argument("--b", required=True, help="the second shape (a positive number, as a string)")
    sub.set_defaults(handler=_cmd_log_beta)

    sub = subparsers.add_parser("chisquare", help="the goodness-of-fit [statistic, df] of observed vs expected")
    sub.add_argument("--observed", required=True, help="the observed counts (a non-empty JSON array of numbers)")
    sub.add_argument("--expected", required=True, help="the expected counts (a JSON array of positive numbers)")
    sub.set_defaults(handler=_cmd_chisquare)

    sub = subparsers.add_parser("shuffle", help="the deterministic permutation of a JSON array under a seed")
    sub.add_argument("--values", required=True, help="the list (a non-empty JSON array)")
    sub.add_argument("--seed", required=True, help="the seed (an integer, as a string — required, never random)")
    sub.set_defaults(handler=_cmd_shuffle)

    sub = subparsers.add_parser("derive-seed", help="the stable integer seed derived from a text handle")
    sub.add_argument("--text", required=True, help="the handle (any string)")
    sub.set_defaults(handler=_cmd_derive_seed)
    sub = subparsers.add_parser("find-peaks", help="the interior local maxima of a JSON array — the indices list")
    sub.add_argument("--values", required=True, help="the list (a JSON array of at least three finite numbers)")
    sub.set_defaults(handler=_cmd_find_peaks)
    sub = subparsers.add_parser("bootstrap", help="the seeded percentile CI [lo, hi] of a carried statistic")
    sub.add_argument("--values", required=True, help="the data (a JSON array of at least two finite numbers)")
    sub.add_argument("--statistic", required=True, help="the carried statistic: mean or median")
    sub.add_argument("--B", required=True, help="the resample count (a positive integer, as a string)")
    sub.add_argument(
        "--level", required=True, help="the confidence level strictly inside (0, 1) (a number, as a string)"
    )
    sub.add_argument("--seed", required=True, help="the seed (an integer, as a string — required, never random)")
    sub.set_defaults(handler=_cmd_bootstrap)
    sub = subparsers.add_parser("sobol", help="the deterministic low-discrepancy Sobol points (d <= 8, zero entropy)")
    sub.add_argument("--dimensions", required=True, help="the dimension count (an integer 1 through 8, as a string)")
    sub.add_argument("--count", required=True, help="the point count (a positive integer, as a string)")
    sub.set_defaults(handler=_cmd_sobol)
    sub = subparsers.add_parser(
        "cubic-spline", help="the natural cubic spline's value at a query point between uniform knots"
    )
    sub.add_argument(
        "--xs", required=True, help="the knot x-coordinates (a JSON array of at least three "
        "strictly increasing, exactly uniformly spaced finite numbers)"
    )
    sub.add_argument(
        "--ys", required=True, help="the knot y-values (a JSON array of finite numbers, the "
        "same length as xs)"
    )
    sub.add_argument(
        "--at", required=True, help="the query point (a number inside the knot range, as a string)"
    )
    sub.set_defaults(handler=_cmd_cubic_spline)
    return parser


def main(argv: list[str] | None = None) -> int:
    """The dispatch — the belt at the handler, the total guard under it (the closed exit set 0|1|2|3).

    Purpose: every op's handler under the belt — the float lane's range
    classes (ValueError/OverflowError -> the float64 range doctrine: the
    float pow's errno-tuple OverflowError, the huge-int->float64
    conversion subclass) and the deep-nesting class (RecursionError ->
    the nesting doctrine) refuse doctrine-shaped at every unruled site;
    the masking risk named — a handler bug can present as a refusal,
    the KAT's rows the guard. THE GUARD: the belt precedes, the total
    guard after — every other Exception (the try widened over parse_args:
    argparse-internal crashes gain the envelope) renders the four-line
    ERROR envelope (_error) and exits 3 — KeyboardInterrupt passes,
    SystemExit passes by construction (argparse's exit-2 and --version's
    exit-0 — BaseException, never Exception's child).
    Refuses when: the handler raises the two classes (the float lane's
    belt — the int lane's 4300-digit cap pre-gated at the doors, the
    emit-side json ValueErrors caught inside the emit helpers, the
    parse ValueErrors already refused via _RefusedError); the parse
    layer raises _RefusedError (the block ALREADY printed at the raise
    site — the catch exits 1 silent, the double-refusal class dead);
    the site arms' bytes byte-identical, the doctrine the same. The ERROR
    lane (exit 3): the unruled Exception classes — the engine's own
    contract broken, never the caller's input's fault (no traceback
    rides; the exception type + message verbatim the provenance). The
    belt's residue stands — a handler bug (or, the try widened, an
    argparse-internal crash) raising ValueError/OverflowError/
    RecursionError still masquerades as a refusal (exit 1, the guard
    blind to the belt's classes — the residue priced and named in the
    README act).
    Re-run: deterministic — same argv, same bytes.
    Touches: stdout/stderr via the handlers; stderr via _error on the crash lane.
    Provenance: kepric-calculate's security stage (their amendment
    #84, the standing ask; the catches at the canonical home — the
    :244 precedent's chain); engine-patch/mis-hint (2026-11-29): the
    float lane's doctrine truthed — the power operand's Next-action
    taught (the log+exp chain at positive bases, the smaller operand
    at negative ones), the int-cap clause retired from this belt;
    Q-refusal-error-split (ruled C, 2026-11-29): the guard act — the
    ERROR envelope emitter _error, the try widened over parse_args,
    exit 3 the guard's return (the closed set 0|1|2|3).
    """
    parser = _build_parser()
    try:
        args = parser.parse_args(argv)
        handler: Callable[[argparse.Namespace], int] = args.handler
        return handler(args)
    except _RefusedError:  # the already-printed refusal — exit silent, one block per refusal
        return 1
    except (ValueError, OverflowError) as exc:
        return _refuse(
            expected=(
                "a result within the representable emission range (the float lane's float64 bound)"
            ),
            found=str(exc),
            next_action=(
                "the smaller operand (the float lane's representable range), or the log+exp "
                "chain exp(b*ln(a)) where the base is positive (a negative base has no ln)"
            ),
        )
    except RecursionError as exc:
        return _refuse(
            expected="values parseable within the engine's nesting bound",
            found=str(exc),
            next_action="flatten the array or reduce the nesting",
        )
    except Exception as exc:  # the total guard — the unruled crash lane: the ERROR envelope, exit 3
        return _error(exc)


if __name__ == "__main__":
    sys.exit(main())
