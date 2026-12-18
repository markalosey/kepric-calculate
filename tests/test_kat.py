"""The G-engine's KAT — the calculate-expansion effort's first seed.

The verification seat's composed battery (packet build/engine-verification,
the G-ENGINE second eyes, kensho, 2026-11-25): the complete engine (30 ops,
scripts/calculate.py at the tool-ambiguity-reduction worktree) fired LIVE —
every case banked at the known-ask specs' section-2 validation lists (the
2026-11-24-calculate-expansion store: build/engine-ask-a.md, -b.md, -c.md,
-d.md, -e.md + engine-exp-residue.md), plus the floor row (ruff + pyright
zero-and-zero, fired from this battery — the kensho pack carries no lint
tool).

THE FORM (the S603 fixed-argv subprocess battery, the U-5 seat-composed
precedent): every row fires the engine as a subprocess — subprocess.run over
[sys.executable, -m kepric_calculate, the op, the --flag=value argv] — and
asserts stdout BYTES. The positive rows build the expected trace line by
json.dumps of the expected {"op","args","result"} object, reproducing the
engine's exact bytes (the compact shape, the raw flag values as sent, the
int coercion at result — 4, never 4.0); the refusal rows pin the doctrine
shape (exit 1, stdout byte-empty, REFUSED / Expected / Found / Next-action
on stderr — never a traceback).

THE HONEST BOUNDARY (FR-MEM-0488): the wrapper channel (the calculate tool
at the seat) serves main's stale engine — this battery's subprocess fire IS
the live proof; the wrapper-channel re-fire rides the post-restart
corollary. The battery channel's sandbox law inherits (the engine is a
pure query; the lake never touched).

THE PLATFORM LAW (FR-MEM-0501, the battery's first fire): the
libm-derived bytes (math.erf's CDF, the inv_cdf refinement, math.lgamma)
are PLATFORM-CLASS — one ULP apart across libm implementations (the
x86-class literals vs this host's Apple libm). The literal rows pin only
platform-stable bytes (the exact-int arithmetic, the pure-parse
divisions); the libm-touched expectations derive IN-PROCESS (the same
stdlib call the engine makes, the same platform) — the byte-assert held,
the libm byte the engine's own determinism domain. A future platform
divergence at any remaining literal row is the venv-pair metadata's
RE-BASELINE EVENT (Q3's ruling).

THE PORT/KAT ADAPTATION (this tree — kepric-calculate): the battery born at
hikari's tree (the birth-home paths named above — scripts/calculate.py at
the tool-ambiguity-reduction worktree — never existed here); the rows,
assertions, and expected bytes VERBATIM, only the invocation constants
adapted: _fire → [sys.executable, -m, "kepric_calculate", *argv] (the
installed artifact, cwd-independent); ENGINE → src/kepric_calculate/engine.py
(this tree's engine home — the floor's ruff/pyright subject, the legs
re-pointed via the constants, the filesAnalyzed guard byte-untouched). The
cure rows' copy (the collaborator's hand, 2026-11-29): hikari's 100-row KAT
copied whole over this battery — the 13 cure rows (the emission-cap class,
the wall pair, the parse doors, the deep-nesting pair) riding verbatim; the
same adaptation class applied again — the invocation adapted, the rows
verbatim.

THE ERROR-SPLIT LANES (Q-refusal-error-split, ruled C, point 6 — the error-split
build stage's KAT rows, 2026-11-29): the three exit lanes the census named —
--version (exit 0, the single source's "prog version" line on stdout, the
module's __version__ read in-process, NEVER the literal — the row
VERSION-INDEPENDENT, the bump the records stage's act), the unknown op
(argparse's own exit 2: usage + "invalid choice" on stderr, stdout byte-empty,
NEVER the four-line block), and the no-extra guard (the mcp seam's exit 2: a
tmp-dir ouncemcp stub whose import raises ImportError, prepended to PYTHONPATH,
the -m kepric_calculate.mcp subprocess → the four-line REFUSED block — the KAT
stays black-box subprocess by law; the in-process pins ride test_error_lane.py,
the wire's rows test_mcp.py).
"""

from __future__ import annotations

import hashlib
import json
import math
import os
import random
import shutil
import statistics
import subprocess
import sys
from pathlib import Path
from typing import Any

import pytest

# The version single source, read in-process (engine.py:102, re-exported at
# __init__:13) — the --version row's expectation derives from the module, NEVER
# the literal: the bump the records stage's act, the row VERSION-INDEPENDENT.
from kepric_calculate import __version__

ROOT = Path(__file__).resolve().parents[1]
ENGINE = ROOT / "src" / "kepric_calculate" / "engine.py"


def _fire(*argv: str) -> subprocess.CompletedProcess[bytes]:
    """The S603 fixed-argv fire — [sys.executable, -m kepric_calculate, the op, the flags]."""
    return subprocess.run([sys.executable, "-m", "kepric_calculate", *argv], capture_output=True, check=False)


def _assert_trace(argv: tuple[str, ...], expected: dict[str, Any]) -> None:
    """The positive row — stdout is the trace line, byte-asserted.

    The expected object json.dumps to the exact engine bytes: the compact
    {"op","args","result"} shape, the raw flag values as sent, the int
    coercion at result (json.dumps(4) is "4" — never "4.0").
    """
    proc = _fire(*argv)
    assert proc.returncode == 0, (argv, proc.stderr.decode("utf-8"))
    assert proc.stderr == b"", (argv, proc.stderr)
    assert proc.stdout == (json.dumps(expected) + "\n").encode("utf-8"), (argv, proc.stdout)


def _assert_refused(argv: tuple[str, ...], *signatures: str) -> None:
    """The refusal row — exit 1, stdout byte-empty, the ThreePart block, never a traceback."""
    proc = _fire(*argv)
    assert proc.returncode == 1, (argv, proc.stdout, proc.stderr)
    assert proc.stdout == b"", (argv, proc.stdout)
    text = proc.stderr.decode("utf-8")
    assert text.startswith("REFUSED\n"), (argv, text)
    assert "\nExpected: " in text, (argv, text)
    assert "\nFound: " in text, (argv, text)
    assert "\nNext-action: " in text, (argv, text)
    assert "Traceback" not in text, (argv, text)
    for signature in signatures:
        assert signature in text, (argv, signature, text)


def _trace_value(value: int | float) -> int | float:
    """The pair emission's int coercion mirrored from the engine's own law
    (the engine's _coerce_result) — an integral float carries no .0 in the
    trace (4, never 4.0)."""
    if isinstance(value, float) and value.is_integer():
        return int(value)
    return value


def _bootstrap_ci(
    values: list[int | float], statistic: str, resamples: int, level: float, seed: int
) -> list[int | float]:
    """Re-derive bootstrap's [lo, hi] in-process — the same seeded stream and
    the same stdlib calls the engine rides (the shuffle row's own derivation
    form), the (n-1) interpolation restated, the pair emission's int coercion
    applied (the engine's _emit_pair law mirrored at _trace_value)."""
    rng = random.Random(seed)
    stats: list[int | float] = []
    for _ in range(resamples):
        resample = rng.choices(values, k=len(values))
        if statistic == "mean":
            stats.append(statistics.fmean(resample))
        else:
            stats.append(statistics.median(resample))
    stats.sort()
    span = len(stats) - 1

    def at(position: float) -> int | float:
        lower = int(position)
        if lower == span:
            return stats[lower]
        fraction = position - lower
        return stats[lower] + fraction * (stats[lower + 1] - stats[lower])

    return [
        _trace_value(at(((1 - level) / 2) * span)),
        _trace_value(at(((1 + level) / 2) * span)),
    ]


# THE SIX (ask A) — the trace lines live; the int coercion pinned (result 4, never 4.0).
_THE_SIX: list[tuple[tuple[str, ...], dict[str, Any]]] = [
    (("add", "--a=2", "--b=2"), {"op": "add", "args": {"a": "2", "b": "2"}, "result": 4}),
    (("add", "--a=2", "--b=3"), {"op": "add", "args": {"a": "2", "b": "3"}, "result": 5}),
    (("divide", "--a=10", "--b=4"), {"op": "divide", "args": {"a": "10", "b": "4"}, "result": 2.5}),
    (("sum", "--values=[1,2,3]"), {"op": "sum", "args": {"values": "[1,2,3]"}, "result": 6}),
    (("count", "--values=[1,2,3]"), {"op": "count", "args": {"values": "[1,2,3]"}, "result": 3}),
]

# ASK B — the Tier-1a band: sqrt, power, factorial, combination, proportion, mean, variance.
_TIER_1A: list[tuple[tuple[str, ...], dict[str, Any]]] = [
    (("sqrt", "--a=4"), {"op": "sqrt", "args": {"a": "4"}, "result": 2}),
    (("power", "--a=0.825", "--b=8"), {"op": "power", "args": {"a": "0.825", "b": "8"}, "result": 0.214600924414215}),
    (("power", "--a=2", "--b=10"), {"op": "power", "args": {"a": "2", "b": "10"}, "result": 1024}),
    (("factorial", "--n=5"), {"op": "factorial", "args": {"n": "5"}, "result": 120}),
    (("combination", "--n=22", "--k=12"), {"op": "combination", "args": {"n": "22", "k": "12"}, "result": 646646}),
    (
        ("proportion", "--part=12", "--whole=22"),
        {"op": "proportion", "args": {"part": "12", "whole": "22"}, "result": 0.5454545454545454},
    ),
    (("mean", "--values=[1,2,3,4]"), {"op": "mean", "args": {"values": "[1,2,3,4]"}, "result": 2.5}),
    (
        ("variance", "--values=[1,2,3,4]", "--form=population"),
        {"op": "variance", "args": {"values": "[1,2,3,4]", "form": "population"}, "result": 1.25},
    ),
    (
        ("variance", "--values=[1,2,3,4]", "--form=sample"),
        {"op": "variance", "args": {"values": "[1,2,3,4]", "form": "sample"}, "result": 1.6666666666666667},
    ),
]

# ASK C — the Tier-1b band: stddev, max, min, median, quantile.
_TIER_1B: list[tuple[tuple[str, ...], dict[str, Any]]] = [
    (
        ("stddev", "--values=[1,2,3,4]", "--form=population"),
        {"op": "stddev", "args": {"values": "[1,2,3,4]", "form": "population"}, "result": 1.118033988749895},
    ),
    (
        ("stddev", "--values=[1,2,3,4]", "--form=sample"),
        {"op": "stddev", "args": {"values": "[1,2,3,4]", "form": "sample"}, "result": 1.2909944487358056},
    ),
    (("max", "--values=[1,5,3]"), {"op": "max", "args": {"values": "[1,5,3]"}, "result": 5}),
    (("min", "--values=[3,1,2]"), {"op": "min", "args": {"values": "[3,1,2]"}, "result": 1}),
    (("median", "--values=[1,3,5,7]"), {"op": "median", "args": {"values": "[1,3,5,7]"}, "result": 4}),
    (("median", "--values=[1,2,3,4]"), {"op": "median", "args": {"values": "[1,2,3,4]"}, "result": 2.5}),
    (
        ("quantile", "--values=[1,2,3,4]", "--p=0.25"),
        {"op": "quantile", "args": {"values": "[1,2,3,4]", "p": "0.25"}, "result": 1.75},
    ),
    (
        ("quantile", "--values=[1,2,3,4]", "--p=0.5"),
        {"op": "quantile", "args": {"values": "[1,2,3,4]", "p": "0.5"}, "result": 2.5},
    ),
    (
        ("quantile", "--values=[1,2,3,4]", "--p=0"),
        {"op": "quantile", "args": {"values": "[1,2,3,4]", "p": "0"}, "result": 1},
    ),
    (
        ("quantile", "--values=[1,2,3,4]", "--p=1"),
        {"op": "quantile", "args": {"values": "[1,2,3,4]", "p": "1"}, "result": 4},
    ),
    (("quantile", "--values=[7]", "--p=0.3"), {"op": "quantile", "args": {"values": "[7]", "p": "0.3"}, "result": 7}),
]

# ASK D — the composites: binom-test's exact-int lane (the KAT headline byte-asserted);
# the p=0.5 proof named (the 0.2.0 likelihood re-baseline's row-comment): the set
# {j : C(n,j) <= C(n,k)} is exactly the mirror pair {j <= n-k} and {j >= k}, its sum
# 2*min(upper,lower) at every k (the even center's raw overcount 1.0 both ways) —
# the likelihood method reproduces the doubling's standing receipts byte-for-byte;
# the k=11 center and k=0 edge rows the proof's own pins; wilson's positive and the
# general-p one-sided atom are the derived rows below.
_COMPOSITES: list[tuple[tuple[str, ...], dict[str, Any]]] = [
    (
        ("binom-test", "--k=12", "--n=22", "--p=0.5", "--sided=two"),
        {"op": "binom-test", "args": {"k": "12", "n": "22", "p": "0.5", "sided": "two"}, "result": 0.8318119049072266},
    ),
    (
        ("binom-test", "--k=12", "--n=22", "--p=0.5", "--sided=one"),
        {"op": "binom-test", "args": {"k": "12", "n": "22", "p": "0.5", "sided": "one"}, "result": 0.4159059524536133},
    ),
    (
        ("binom-test", "--k=0", "--n=0", "--p=0.5", "--sided=two"),
        {"op": "binom-test", "args": {"k": "0", "n": "0", "p": "0.5", "sided": "two"}, "result": 1},
    ),
    (
        ("binom-test", "--k=11", "--n=22", "--p=0.5", "--sided=two"),
        {"op": "binom-test", "args": {"k": "11", "n": "22", "p": "0.5", "sided": "two"}, "result": 1},
    ),
    (
        ("binom-test", "--k=0", "--n=22", "--p=0.5", "--sided=two"),
        {"op": "binom-test", "args": {"k": "0", "n": "22", "p": "0.5", "sided": "two"}, "result": 4.76837158203125e-07},
    ),
]

# ASK E — the final band: normal-cdf/ppf, the log-space tier (exp's residue row below);
# log-combination, chisquare, shuffle, derive-seed are the derived rows below.
_FINAL_BAND: list[tuple[tuple[str, ...], dict[str, Any]]] = [
    (("normal-cdf", "--x=0"), {"op": "normal-cdf", "args": {"x": "0"}, "result": 0.5}),
    (("log", "--a=1"), {"op": "log", "args": {"a": "1"}, "result": 0}),
    (("exp", "--a=1"), {"op": "exp", "args": {"a": "1"}, "result": 2.718281828459045}),
    (("exp", "--a=0"), {"op": "exp", "args": {"a": "0"}, "result": 1}),
    (("exp", "--a=-1"), {"op": "exp", "args": {"a": "-1"}, "result": 0.36787944117144233}),
    (("log-beta", "--a=1", "--b=1"), {"op": "log-beta", "args": {"a": "1", "b": "1"}, "result": 0}),
]

# THE INCLUSIONS (the 0.4.0 ruling, 2026-12-14) — find-peaks first: the strict
# interior local maxima, the indices-list emission (the list form); the plateau
# ruling and the endpoint exclusion pinned in one row; the ruled degenerate
# answer — a monotone length-3 array the well-defined EMPTY indices list.
_FIND_PEAKS: list[tuple[tuple[str, ...], dict[str, Any]]] = [
    (
        ("find-peaks", "--values=[1,3,2,5,4,7,6]"),
        {"op": "find-peaks", "args": {"values": "[1,3,2,5,4,7,6]"}, "result": [1, 3, 5]},
    ),
    (("find-peaks", "--values=[1,2,3]"), {"op": "find-peaks", "args": {"values": "[1,2,3]"}, "result": []}),
    (
        ("find-peaks", "--values=[5,1,3,3,4,1,9]"),
        {"op": "find-peaks", "args": {"values": "[5,1,3,3,4,1,9]"}, "result": [4]},
    ),
    (
        ("find-peaks", "--values=[0.5,1.5,1.0,2.5,2.0]"),
        {"op": "find-peaks", "args": {"values": "[0.5,1.5,1.0,2.5,2.0]"}, "result": [1, 3]},
    ),
]

# THE INCLUSIONS (the 0.4.0 ruling, 2026-12-14) — sobol third: the zero-entropy
# low-discrepancy points; the first point the zero vector (pinned twice in the
# captured prior art), the d=1 walk and the d=2 sample rows (the classic and
# Joe-Kuo tables' agreement zone — the published sample output's own bytes).
_SOBOL: list[tuple[tuple[str, ...], dict[str, Any]]] = [
    (
        ("sobol", "--dimensions=2", "--count=1"),
        {"op": "sobol", "args": {"dimensions": "2", "count": "1"}, "result": [[0, 0]]},
    ),
    (
        ("sobol", "--dimensions=1", "--count=8"),
        {
            "op": "sobol",
            "args": {"dimensions": "1", "count": "8"},
            "result": [[0], [0.5], [0.75], [0.25], [0.375], [0.875], [0.625], [0.125]],
        },
    ),
    (
        ("sobol", "--dimensions=2", "--count=4"),
        {
            "op": "sobol",
            "args": {"dimensions": "2", "count": "4"},
            "result": [[0, 0], [0.5, 0.5], [0.75, 0.25], [0.25, 0.75]],
        },
    ),
]

# THE DEEPENING (the 0.5.0 ruling, 2026-12-17) — cubic-spline: the natural cubic
# spline at a query point, the sub-sample story composing on find-peaks (the
# peak-time-of-a-metric between samples); the dyadic values EXACT through the
# float chain (the attack-verified derivations).
_CUBIC_SPLINE: list[tuple[tuple[str, ...], dict[str, Any]]] = [
    (
        ("cubic-spline", "--xs=[0,1,2,3]", "--ys=[0,3,2,0]", "--at=1.5"),
        {
            "op": "cubic-spline",
            "args": {"xs": "[0,1,2,3]", "ys": "[0,3,2,0]", "at": "1.5"},
            "result": 2.875,
        },
    ),
    (
        ("cubic-spline", "--xs=[0,1,2,3]", "--ys=[0,3,2,0]", "--at=1"),
        {
            "op": "cubic-spline",
            "args": {"xs": "[0,1,2,3]", "ys": "[0,3,2,0]", "at": "1"},
            "result": 3,
        },
    ),
    (
        ("cubic-spline", "--xs=[0,1,2,3]", "--ys=[0,3,2,0]", "--at=0"),
        {
            "op": "cubic-spline",
            "args": {"xs": "[0,1,2,3]", "ys": "[0,3,2,0]", "at": "0"},
            "result": 0,
        },
    ),
    (
        ("cubic-spline", "--xs=[0,1,2,3]", "--ys=[0,3,2,0]", "--at=3"),
        {
            "op": "cubic-spline",
            "args": {"xs": "[0,1,2,3]", "ys": "[0,3,2,0]", "at": "3"},
            "result": 0,
        },
    ),
    (
        ("cubic-spline", "--xs=[10,11,12,13]", "--ys=[0,3,2,0]", "--at=11.5"),
        {
            "op": "cubic-spline",
            "args": {"xs": "[10,11,12,13]", "ys": "[0,3,2,0]", "at": "11.5"},
            "result": 2.875,
        },
    ),
    (
        ("cubic-spline", "--xs=[0,0.5,1.0]", "--ys=[1,2,4]", "--at=0.75"),
        {
            "op": "cubic-spline",
            "args": {"xs": "[0,0.5,1.0]", "ys": "[1,2,4]", "at": "0.75"},
            "result": 2.90625,
        },
    ),
]

# THE REFUSAL ROWS — every refusal domain banked at the section-2 lists (argv, signature phrases).
_REFUSALS: list[tuple[tuple[str, ...], tuple[str, ...]]] = [
    # ask A — the finiteness contract + the two standing refusals (unchanged)
    (("sum", "--values=[NaN]"), ("sum totals finite numbers only", "finiteness contract")),
    (("divide", "--a=1", "--b=0"), ("division by zero is mathematically impossible",)),
    (("add", "--a=two", "--b=2"), ("a non-numeric string (prose, not a number)",)),
    # ask B
    (("sqrt", "--a=-1"), ("negative radicand has no real root",)),
    (("power", "--a=0", "--b=0"), ("the zero-base form is mathematically impossible",)),
    (("power", "--a=-4", "--b=0.5"), ("a negative base with a non-integer exponent",)),
    (("factorial", "--n=5.0"), ("a non-integer string", "the int contract")),
    (("factorial", "--n=-1"), ("the factorial of a negative count is undefined",)),
    (("combination", "--n=5", "--k=6"), ("the selection exceeds the population",)),
    (("proportion", "--part=1", "--whole=0"), ("no number is the quotient",)),
    (("mean", "--values=[]"), ("an empty array",)),
    (("mean", "--values=[NaN]"), ("finiteness contract",)),
    (("variance", "--values=[5]", "--form=sample"), ("the sample denominator n-1 is zero",)),
    (("variance", "--values=[1,2]", "--form=bogus"), ("outside the legal vocabulary",)),
    # ask C
    (("stddev", "--values=[5]", "--form=sample"), ("the sample denominator n-1 is zero",)),
    (("stddev", "--values=[1,2]", "--form=bogus"), ("outside the legal vocabulary",)),
    (("max", "--values=[]"), ("an empty array",)),
    (("max", "--values=[NaN]"), ("finiteness contract",)),
    (("quantile", "--values=[1,2]", "--p=1.5"), ("outside [0, 1]",)),
    (("quantile", "--values=[1,2]", "--p=abc"), ("a non-numeric string (prose, not a number)",)),
    # ask D — the composites' domain guards + the OverflowError lane
    (("wilson", "--k=23", "--n=22", "--z=1.96"), ("outside the Wilson domain",)),
    (("wilson", "--k=1", "--n=0", "--z=1.96"), ("outside the Wilson domain",)),
    (("wilson", "--k=12", "--n=22", "--z=0"), ("outside the Wilson domain",)),
    (("wilson", "--k=12.5", "--n=22", "--z=1.96"), ("a non-integer string",)),
    (
        ("binom-test", "--k=1000", "--n=2000", "--p=0.3", "--sided=two"),
        ("overflow float64 at general p", "log-space lane"),
    ),
    (
        ("binom-test", "--k=0", "--n=10001", "--p=0.5", "--sided=one"),
        ("compute-cost ceiling", "log-combination", "normal-cdf"),
    ),
    (("binom-test", "--k=12", "--n=22", "--p=0.5", "--sided=bogus"), ("outside the legal vocabulary",)),
    (("binom-test", "--k=12", "--n=22", "--p=1.5", "--sided=two"), ("outside the binomial domain",)),
    (("binom-test", "--k=-1", "--n=22", "--p=0.5", "--sided=two"), ("outside the binomial domain",)),
    (("binom-test", "--k=12", "--n=22.5", "--p=0.5", "--sided=two"), ("a non-integer string",)),
    # ask E — the final band's domain guards
    (("normal-cdf", "--x=abc"), ("a non-numeric string (prose, not a number)",)),
    (("normal-ppf", "--q=0"), ("strictly inside (0, 1)",)),
    (("normal-ppf", "--q=1.5"), ("strictly inside (0, 1)",)),
    (("log", "--a=0"), ("the log of a non-positive number is undefined",)),
    (("log", "--a=-1"), ("the log of a non-positive number is undefined",)),
    (("log-factorial", "--n=-1"), ("the log-factorial of a negative count is undefined",)),
    (("log-factorial", "--n=5.5"), ("a non-integer string",)),
    (("log-combination", "--n=5", "--k=6"), ("outside the combination domain",)),
    (("log-beta", "--a=0", "--b=1"), ("the Beta of a non-positive argument is undefined",)),
    (("chisquare", "--observed=[1]", "--expected=[0]"), ("an expected cell is <= 0",)),
    (("chisquare", "--observed=[1,2]", "--expected=[1]"), ("the lengths differ",)),
    (
        ("shuffle", "--values=[1,2,3]", "--seed=abc"),
        (
            "the seed is REQUIRED",
            "via derive-seed",
        ),
    ),
    (("shuffle", "--values=[]", "--seed=1"), ("an empty array",)),
    # THE EMISSION-CAP CURE (the standing ask, amendment 19; kepric-calculate's
    # security receipts): the doctrine block at the big-integer boundary, never
    # a traceback — the pre-gate's door, the belt's OverflowError arm, the band
    # row, the wall's far side.
    (("factorial", "--n=2000"), ("past the 4300-digit emission cap", "log-space lane")),
    (("power", "--a=10", "--b=10000"), ("past the 4300-digit emission cap",)),
    (("factorial", "--n=9223372036854775808"), ("past the 4300-digit emission cap",)),
    (("power", "--a=1e10", "--b=400"), ("the representable emission range",)),
    (("combination", "--n=100000", "--k=50000"), ("past the 4300-digit emission cap", "log-space lane")),
    (("power", "--a=2", "--b=14285"), ("past the 4300-digit emission cap",)),
    (("power", "--a=10", "--b=4300"), ("Exceeds the limit (4300 digits)", "log-space lane")),
    # THE INCLUSIONS (2026-12-14) — find-peaks' ruled refusal domains: the
    # shorter-than-three class (no interior index can exist); the empty array and
    # the finiteness contract riding _require_numeric_array's existing doctrine.
    (("find-peaks", "--values=[7]"), ("shorter than three", "at least three numbers")),
    (("find-peaks", "--values=[1,2]"), ("shorter than three", "no interior index can exist")),
    (("find-peaks", "--values=[]"), ("an empty array", "of nothing is undefined")),
    (("find-peaks", "--values=[1,NaN,3]"), ("finiteness contract",)),
    # THE INCLUSIONS (2026-12-14) — bootstrap's ruled refusal domains: the seed
    # door (shuffle's own teaching block), the B and level domains, the B*n
    # pre-gate (the work bound refused BEFORE the first draw), the statistic
    # vocabulary, the single-observation degenerate; the empty array and the
    # finiteness contract riding _require_numeric_array's existing doctrine.
    (
        ("bootstrap", "--values=[1,2,3]", "--statistic=mean", "--B=0", "--level=0.95", "--seed=42"),
        ("a non-positive resample count",),
    ),
    (
        (
            "bootstrap",
            "--values=[1,2,3]",
            "--statistic=mode",
            "--B=100",
            "--level=0.95",
            "--seed=42",
        ),
        ("outside the legal vocabulary",),
    ),
    (
        ("bootstrap", "--values=[1,2,3]", "--statistic=mean", "--B=100", "--level=1", "--seed=42"),
        ("strictly inside (0, 1)",),
    ),
    (
        (
            "bootstrap",
            "--values=[1,2,3]",
            "--statistic=mean",
            "--B=100",
            "--level=0.95",
            "--seed=abc",
        ),
        ("the seed is REQUIRED", "via derive-seed"),
    ),
    (
        ("bootstrap", "--values=[7]", "--statistic=mean", "--B=100", "--level=0.95", "--seed=42"),
        ("degenerate", "every resample is itself"),
    ),
    (
        ("bootstrap", "--values=[]", "--statistic=mean", "--B=100", "--level=0.95", "--seed=42"),
        ("an empty array",),
    ),
    (
        (
            "bootstrap",
            "--values=[1,NaN,3]",
            "--statistic=mean",
            "--B=100",
            "--level=0.95",
            "--seed=42",
        ),
        ("finiteness contract",),
    ),
    (
        (
            "bootstrap",
            "--values=[1,2,3,4,5,6,7,8,9,10]",
            "--statistic=mean",
            "--B=1000001",
            "--level=0.95",
            "--seed=42",
        ),
        ("past the compute-cost ceiling", "the smaller B or the shorter values"),
    ),
    # THE INCLUSIONS (2026-12-14) — sobol's ruled refusal domains: the d-ceiling
    # (the classic table's extent, named), the non-positive dimensions and count,
    # the non-integer forms riding _require_int's existing doctrine, and the
    # count*dimensions pre-gate (the work bound refused BEFORE the first point).
    (("sobol", "--dimensions=0", "--count=4"), ("a dimension count from 1 through 8",)),
    (
        ("sobol", "--dimensions=9", "--count=4"),
        ("past the table's 8 dimensions", "the d-ceiling"),
    ),
    (("sobol", "--dimensions=1.5", "--count=4"), ("the int contract",)),
    (("sobol", "--dimensions=2", "--count=0"), ("a non-positive point count",)),
    (("sobol", "--dimensions=2", "--count=abc"), ("the int contract",)),
    (
        ("sobol", "--dimensions=8", "--count=1250001"),
        ("past the compute-cost ceiling", "the smaller count or the fewer dimensions"),
    ),
    # THE DEEPENING (2026-12-17) — cubic-spline's ruled refusal domains: the
    # degenerate knots (too few, the duplicate), the uniformity law (the integer
    # and the decimal-grid classes), the pairing contract, the query range, the
    # finiteness contract, the type contract, and the scale degenerate (the
    # system divides by h*h — the attack's cycle-1 catch).
    (("cubic-spline", "--xs=[0,1]", "--ys=[1,2]", "--at=0.5"), ("fewer than three", "straight line")),
    (("cubic-spline", "--xs=[0,1,1,2]", "--ys=[1,2,3,4]", "--at=2"), ("strictly increasing", "duplicate")),
    (("cubic-spline", "--xs=[0,1,3]", "--ys=[1,2,3]", "--at=2"), ("uniform adjacent spacing", "exact-compare")),
    (("cubic-spline", "--xs=[0,0.1,0.2,0.3]", "--ys=[1,2,3,4]", "--at=0.2"), ("exact-compare", "dyadic")),
    (("cubic-spline", "--xs=[0,1,2]", "--ys=[1,2]", "--at=1"), ("same length", "pair")),
    (("cubic-spline", "--xs=[0,1,2]", "--ys=[0,3,2]", "--at=3.5"), ("knot range", "never extrapolates")),
    (("cubic-spline", "--xs=[0,1,2]", "--ys=[1,NaN,3]", "--at=1"), ("finiteness contract", "finite numbers")),
    (("cubic-spline", "--xs=[0,1,2]", "--ys=[1,2,3]", "--at=abc"), ("at as a number", "prose")),
    (("cubic-spline", "--xs=[0,1e-200,2e-200]", "--ys=[1,2,3]", "--at=1e-200"), ("representable", "rescale")),
]


@pytest.mark.parametrize(("argv", "expected"), _THE_SIX)
def test_the_six_trace_lines(argv: tuple[str, ...], expected: dict[str, Any]) -> None:
    """Ask A's positives — the trace line live; the int coercion pinned (4, never 4.0)."""
    _assert_trace(argv, expected)


@pytest.mark.parametrize(("argv", "expected"), _TIER_1A)
def test_the_tier_1a_positives(argv: tuple[str, ...], expected: dict[str, Any]) -> None:
    """Ask B's positives — the seven Tier-1a ops fired live."""
    _assert_trace(argv, expected)


@pytest.mark.parametrize(("argv", "expected"), _TIER_1B)
def test_the_tier_1b_positives(argv: tuple[str, ...], expected: dict[str, Any]) -> None:
    """Ask C's positives — the five Tier-1b ops fired live."""
    _assert_trace(argv, expected)


@pytest.mark.parametrize(("argv", "expected"), _COMPOSITES)
def test_the_composite_positives(argv: tuple[str, ...], expected: dict[str, Any]) -> None:
    """Ask D's positives — the exact-int lane; the KAT headline byte-asserted."""
    _assert_trace(argv, expected)


@pytest.mark.parametrize(("argv", "expected"), _FINAL_BAND)
def test_the_final_band_positives(argv: tuple[str, ...], expected: dict[str, Any]) -> None:
    """Ask E's positives — the final band's banked values fired live."""
    _assert_trace(argv, expected)


@pytest.mark.parametrize(("argv", "expected"), _FIND_PEAKS)
def test_the_find_peaks_positives(argv: tuple[str, ...], expected: dict[str, Any]) -> None:
    """The inclusions' first op — the indices list byte-asserted (the list form)."""
    _assert_trace(argv, expected)


@pytest.mark.parametrize(("argv", "expected"), _SOBOL)
def test_the_sobol_positives(argv: tuple[str, ...], expected: dict[str, Any]) -> None:
    """The inclusions' third op — the dyadic d-tuple rows byte-asserted (the list-of-lists form)."""
    _assert_trace(argv, expected)


@pytest.mark.parametrize(("argv", "expected"), _CUBIC_SPLINE)
def test_the_cubic_spline_positives(argv: tuple[str, ...], expected: dict[str, Any]) -> None:
    """The deepening's op — the dyadic spline values byte-asserted (the scalar form)."""
    _assert_trace(argv, expected)


@pytest.mark.parametrize(("argv", "signatures"), _REFUSALS)
def test_the_refusal_domains(argv: tuple[str, ...], signatures: tuple[str, ...]) -> None:
    """Every refusal row — exit 1, stdout byte-empty, the ThreePart block, never a traceback."""
    _assert_refused(argv, *signatures)


def test_wilson_pair_form_and_derivation() -> None:
    """wilson 12 22 1.96 — the [lo, hi] pair; the derivation restated, the bytes pinned here."""
    phat = 12 / 22
    z = 1.96
    d = 1 + z * z / 22
    center = (phat + z * z / (2 * 22)) / d
    half = z * math.sqrt(phat * (1 - phat) / 22 + z * z / (4 * 22 * 22)) / d
    lo = center - half
    hi = center + half
    assert lo <= hi
    assert 0.34 < lo < 0.35  # ask D's derivation corroboration
    assert 0.73 < hi < 0.74
    _assert_trace(
        ("wilson", "--k=12", "--n=22", "--z=1.96"),
        {"op": "wilson", "args": {"k": "12", "n": "22", "z": "1.96"}, "result": [lo, hi]},
    )


def test_binom_test_general_p_one_sided() -> None:
    """binom-test 17 22 0.75 one — the power-ladder atom (the general-p float-terms class)."""
    expected = sum(math.comb(22, j) * 0.75**j * 0.25 ** (22 - j) for j in range(17, 23))
    _assert_trace(
        ("binom-test", "--k=17", "--n=22", "--p=0.75", "--sided=one"),
        {"op": "binom-test", "args": {"k": "17", "n": "22", "p": "0.75", "sided": "one"}, "result": expected},
    )


def test_binom_test_general_p_two_sided_likelihood() -> None:
    """binom-test 8 22 0.3 two — the likelihood method's re-baselined asymmetric case
    (the qualifying set {0..4, 8..22}: P(X=5) > P(X=8), the mode at 6 excluded); the
    exact rational over 10^22 corroborating — the standard 0.493298074938894 vs the
    old doubling's 0.6574986469808792 (the re-baseline's named delta; the expected
    derives in-process, the platform law at FR-MEM-0501)."""
    pmf = [math.comb(22, j) * 0.3**j * (1 - 0.3) ** (22 - j) for j in range(23)]
    expected = sum(m for m in pmf if m <= pmf[8])
    exact = (
        sum(math.comb(22, j) * 3**j * 7 ** (22 - j) for j in range(5))
        + 10**22
        - sum(math.comb(22, j) * 3**j * 7 ** (22 - j) for j in range(8))
    ) / 10**22
    assert abs(expected - exact) < 1e-12
    _assert_trace(
        ("binom-test", "--k=8", "--n=22", "--p=0.3", "--sided=two"),
        {"op": "binom-test", "args": {"k": "8", "n": "22", "p": "0.3", "sided": "two"}, "result": expected},
    )


def test_binom_test_anticonservative_class_dead() -> None:
    """binom-test 4 22 0.3 two — the anticonservative class dead (the 0.2.0 ruling):
    the old doubling's 0.3290975028969076 UNDERSTATED the exact standard
    0.35100613024446287 at k=4 (the dangerous direction — a statistics tool never
    understating a p-value); the likelihood sum the standard's equal."""
    pmf = [math.comb(22, j) * 0.3**j * (1 - 0.3) ** (22 - j) for j in range(23)]
    expected = sum(m for m in pmf if m <= pmf[4])
    exact = (
        sum(math.comb(22, j) * 3**j * 7 ** (22 - j) for j in range(5))
        + 10**22
        - sum(math.comb(22, j) * 3**j * 7 ** (22 - j) for j in range(9))
    ) / 10**22
    assert abs(expected - exact) < 1e-12
    assert expected > 0.3290975028969076  # the old understatement never again
    _assert_trace(
        ("binom-test", "--k=4", "--n=22", "--p=0.3", "--sided=two"),
        {"op": "binom-test", "args": {"k": "4", "n": "22", "p": "0.3", "sided": "two"}, "result": expected},
    )


def test_log_combination_is_ln_646646() -> None:
    """log-combination 22 12 — the lgamma chain (ln C(22,12) = ln 646646, corroborated)."""
    expected = math.lgamma(23) - math.lgamma(13) - math.lgamma(11)
    assert abs(expected - math.log(646646)) < 1e-9
    _assert_trace(
        ("log-combination", "--n=22", "--k=12"),
        {"op": "log-combination", "args": {"n": "22", "k": "12"}, "result": expected},
    )


def test_normal_cdf_derived() -> None:
    """normal-cdf 1.96 — the erf byte is platform-class (FR-MEM-0501): derived in-process."""
    expected = statistics.NormalDist().cdf(1.96)
    _assert_trace(
        ("normal-cdf", "--x=1.96"),
        {"op": "normal-cdf", "args": {"x": "1.96"}, "result": expected},
    )


def test_normal_ppf_derived() -> None:
    """normal-ppf 0.975 — the refinement byte is platform-class (FR-MEM-0501): derived."""
    expected = statistics.NormalDist().inv_cdf(0.975)
    _assert_trace(
        ("normal-ppf", "--q=0.975"),
        {"op": "normal-ppf", "args": {"q": "0.975"}, "result": expected},
    )


def test_log_factorial_derived() -> None:
    """log-factorial 5 — the lgamma byte is platform-class (FR-MEM-0501): derived + corroborated."""
    expected = math.lgamma(6)
    assert abs(expected - math.log(120)) < 1e-9
    _assert_trace(
        ("log-factorial", "--n=5"),
        {"op": "log-factorial", "args": {"n": "5"}, "result": expected},
    )


def test_chisquare_pair_form() -> None:
    """chisquare [14,8] vs [11,11] — the [statistic, df] pair (18/11, df 1)."""
    expected_statistic = sum((o - e) ** 2 / e for o, e in zip([14, 8], [11, 11], strict=True))
    _assert_trace(
        ("chisquare", "--observed=[14,8]", "--expected=[11,11]"),
        {"op": "chisquare", "args": {"observed": "[14,8]", "expected": "[11,11]"}, "result": [expected_statistic, 1]},
    )


def test_shuffle_permutation_and_determinism() -> None:
    """shuffle [1,2,3] seed=42 — the deterministic permutation + the IDENTICAL RE-RUN."""
    expected_permutation = [1, 2, 3]
    random.Random(42).shuffle(expected_permutation)
    expected_line = json.dumps(
        {"op": "shuffle", "args": {"values": "[1,2,3]", "seed": "42"}, "result": expected_permutation}
    )
    first = _fire("shuffle", "--values=[1,2,3]", "--seed=42")
    assert first.returncode == 0, first.stderr
    assert first.stdout == (expected_line + "\n").encode("utf-8"), first.stdout
    second = _fire("shuffle", "--values=[1,2,3]", "--seed=42")
    assert second.stdout == first.stdout  # the determinism proof — identical trace bytes


def test_derive_seed_blake2b_form() -> None:
    """derive-seed RUN-0001 — the stable blake2b int (prioritree's derive_seed form, byte-parity)."""
    expected = int.from_bytes(hashlib.blake2b(b"RUN-0001").digest()[:8], "big")
    _assert_trace(
        ("derive-seed", "--text=RUN-0001"),
        {"op": "derive-seed", "args": {"text": "RUN-0001"}, "result": expected},
    )


def test_find_peaks_determinism() -> None:
    """find-peaks [1,3,2,5,4,7,6] twice — pure comparison, the IDENTICAL RE-RUN bytes."""
    expected_line = json.dumps(
        {"op": "find-peaks", "args": {"values": "[1,3,2,5,4,7,6]"}, "result": [1, 3, 5]}
    )
    first = _fire("find-peaks", "--values=[1,3,2,5,4,7,6]")
    assert first.returncode == 0, first.stderr
    assert first.stdout == (expected_line + "\n").encode("utf-8"), first.stdout
    second = _fire("find-peaks", "--values=[1,3,2,5,4,7,6]")
    assert second.stdout == first.stdout  # the determinism proof — identical trace bytes


def test_bootstrap_mean_ci_derived() -> None:
    """bootstrap mean [1,2,3,4,5] B=100 level=0.95 seed=42 — the [lo, hi]
    pair byte-asserted, the expectation re-derived in-process (the shuffle
    row's own form: random.Random(42) the seeded seam, statistics.fmean the
    same stdlib call the standalone op fires, the (n-1) interpolation the
    quantile op's own method); the CI bounds sane — lo <= point <= hi."""
    expected = _bootstrap_ci([1, 2, 3, 4, 5], "mean", 100, 0.95, 42)
    lo, hi = expected
    point = statistics.fmean([1, 2, 3, 4, 5])
    assert lo <= point <= hi
    _assert_trace(
        ("bootstrap", "--values=[1,2,3,4,5]", "--statistic=mean", "--B=100", "--level=0.95", "--seed=42"),
        {
            "op": "bootstrap",
            "args": {"values": "[1,2,3,4,5]", "statistic": "mean", "B": "100", "level": "0.95", "seed": "42"},
            "result": expected,
        },
    )


def test_bootstrap_median_ci_derived() -> None:
    """bootstrap median [1,2,3,4,5,6,7,8,9,10] B=200 level=0.9 seed=7 — the
    article's own example class (the median's CI, the case with no tidy
    textbook formula), the same in-process derivation; the bounds sane: the
    standalone median's own point inside the interval."""
    expected = _bootstrap_ci([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], "median", 200, 0.9, 7)
    lo, hi = expected
    point = statistics.median([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    assert lo <= point <= hi
    _assert_trace(
        (
            "bootstrap",
            "--values=[1,2,3,4,5,6,7,8,9,10]",
            "--statistic=median",
            "--B=200",
            "--level=0.9",
            "--seed=7",
        ),
        {
            "op": "bootstrap",
            "args": {
                "values": "[1,2,3,4,5,6,7,8,9,10]",
                "statistic": "median",
                "B": "200",
                "level": "0.9",
                "seed": "7",
            },
            "result": expected,
        },
    )


def test_bootstrap_determinism_same_seed() -> None:
    """bootstrap twice at the same seed — the resample stream a pure function
    of the seed, the IDENTICAL RE-RUN bytes (the determinism law, the
    shuffle row's own form)."""
    argv = (
        "bootstrap",
        "--values=[1.5,2.25,3.125,4.5,5.75,6.5,7.125,8.25,9.5,10.75]",
        "--statistic=mean",
        "--B=200",
        "--level=0.95",
        "--seed=42",
    )
    first = _fire(*argv)
    assert first.returncode == 0, first.stderr
    second = _fire(*argv)
    assert second.stdout == first.stdout  # the determinism proof — identical trace bytes


def test_bootstrap_different_seed_different_stream() -> None:
    """bootstrap seed 42 vs seed 43 — a different seed, a different resample
    stream: the trace lines DIFFER (the pure-function proof's complement; the
    pair verified distinct at the row's landing — the engine's own determinism
    makes the pin permanent)."""
    first = _fire(
        "bootstrap",
        "--values=[1.5,2.25,3.125,4.5,5.75,6.5,7.125,8.25,9.5,10.75]",
        "--statistic=mean",
        "--B=200",
        "--level=0.95",
        "--seed=42",
    )
    assert first.returncode == 0, first.stderr
    second = _fire(
        "bootstrap",
        "--values=[1.5,2.25,3.125,4.5,5.75,6.5,7.125,8.25,9.5,10.75]",
        "--statistic=mean",
        "--B=200",
        "--level=0.95",
        "--seed=43",
    )
    assert second.returncode == 0, second.stderr
    assert second.stdout != first.stdout  # the different-seed proof — the streams differ


def test_sobol_determinism_no_seed_axis() -> None:
    """sobol dimensions=3 count=16 twice — ZERO ENTROPY (no seed at all), the
    IDENTICAL RE-RUN bytes: the index the only driver, the purest determinism
    in the engine."""
    argv = ("sobol", "--dimensions=3", "--count=16")
    first = _fire(*argv)
    assert first.returncode == 0, first.stderr
    second = _fire(*argv)
    assert second.stdout == first.stdout  # the determinism proof — identical trace bytes


def test_sobol_first_power_of_two_coordinates_distinct() -> None:
    """sobol dimensions=1 count=8 — the first 2^3 points' dimension-1 coordinates
    are k/2^3 for k = 0..7 (the bit-reversal permutation): DISTINCT by
    construction, the low-discrepancy property pinned in-form."""
    first = _fire("sobol", "--dimensions=1", "--count=8")
    assert first.returncode == 0, first.stderr
    coords = [row[0] for row in json.loads(first.stdout)["result"]]
    assert len(coords) == 8
    assert len(set(coords)) == 8  # the first-2^m distinct property
    assert set(coords) == {k / 8 for k in range(8)}  # the dyadic partition, exactly


def test_cubic_spline_determinism() -> None:
    """cubic-spline xs=[0,1,2,3] ys=[0,3,2,0] at=1.5 twice — the IDENTICAL
    RE-RUN bytes: pure +,-,*,/ arithmetic through the whole chain, no entropy,
    no seed — the same inputs always the same trace bytes."""
    argv = ("cubic-spline", "--xs=[0,1,2,3]", "--ys=[0,3,2,0]", "--at=1.5")
    first = _fire(*argv)
    assert first.returncode == 0, first.stderr
    second = _fire(*argv)
    assert second.stdout == first.stdout  # the determinism proof — identical trace bytes


def test_the_exp_residue_three_part_refusal_never_a_traceback() -> None:
    """exp 1000 — the ruled unrepresentable refusal (FR-MEM-0496's cure), never a traceback."""
    _assert_refused(
        ("exp", "--a=1000"),
        "e^a overflows float64 (the representable range)",
        "rescale the exponent, or route the chain through the log-space lane",
    )


def test_the_floor_ruff_and_pyright_zero_and_zero() -> None:
    """The floor fired from the battery's own lane — ruff + pyright, zero findings each.

    The kensho pack carries no lint tool (FR-MEM-0434's class), so the floor
    rides the same fixed-argv subprocess form: ruff check under the tree's
    [tool.ruff] config; pyright --outputjson with the filesAnalyzed guard
    (the 0-files false-clean class, RN-TLDH-05) at the engine and this file.
    """
    battery = Path(__file__).resolve()
    ruff = shutil.which("ruff") or str(Path(sys.executable).parent / "ruff")
    linted = subprocess.run(
        [ruff, "check", str(ENGINE), str(battery)],
        capture_output=True,
        check=False,
        cwd=str(ROOT),
    )
    assert linted.returncode == 0, (linted.stdout + linted.stderr).decode("utf-8")
    pyright = shutil.which("pyright") or str(Path(sys.executable).parent / "pyright")
    typed = subprocess.run(
        [pyright, "--outputjson", str(ENGINE), str(battery)],
        capture_output=True,
        check=False,
        cwd=str(ROOT),
        env={**os.environ, "PYRIGHT_PYTHON_IGNORE_WARNINGS": "1"},
    )
    payload = json.loads(typed.stdout)
    summary = payload["summary"]
    files_analyzed = payload.get("filesAnalyzed", summary.get("filesAnalyzed", 0))
    assert files_analyzed >= 1, typed.stdout
    assert summary["errorCount"] == 0, typed.stdout
    assert summary["warningCount"] == 0, typed.stdout
    assert summary["informationCount"] == 0, typed.stdout


def test_the_wall_positive_at_cap() -> None:
    """power 2^14284 — the wall's positive: the maximal legal emission (4300 digits)."""
    _assert_trace(
        ("power", "--a=2", "--b=14284"),
        {"op": "power", "args": {"a": "2", "b": "14284"}, "result": 2**14284},
    )


def test_the_factorial_boundary_emit() -> None:
    """factorial 1558 — the band edge's positive: the maximal legal factorial emitted
    (the lgamma estimate ~4299.38 below the cap, the true result exactly 4300 digits);
    the expected derives in-process, the platform law at FR-MEM-0501."""
    _assert_trace(
        ("factorial", "--n=1558"),
        {"op": "factorial", "args": {"n": "1558"}, "result": math.factorial(1558)},
    )


def test_the_factorial_boundary_refusal() -> None:
    """factorial 1559 — the band edge's refusal: the door's estimated-digits block,
    the log-space lane the Next-action."""
    _assert_refused(
        ("factorial", "--n=1559"),
        "estimated",
        "past the 4300-digit emission cap",
        "log-factorial",
    )


def test_the_sum_catch() -> None:
    """sum [5*10^4299 x2] — the emission catch (the values-carried lane's only guard)."""
    _assert_refused(
        ("sum", "--values=" + json.dumps([5 * 10**4299, 5 * 10**4299])),
        "Exceeds the limit (4300 digits)",
    )


def test_the_json_parse_door() -> None:
    """sum with a 4302-digit literal — the parse door (the cap inside json.loads)."""
    _assert_refused(
        ("sum", "--values=[" + "1" + "0" * 4301 + "]"),
        "value has 4302 digits",
    )


def test_the_scalar_parse_door() -> None:
    """factorial at a 4301-digit literal — the int(text) door (the interpreter-wide cap)."""
    _assert_refused(
        ("factorial", "--n=" + "1" + "0" * 4300),
        "Exceeds the limit (4300 digits)",
    )


def test_the_safe_depth_nest() -> None:
    """sum at a 100-deep nest — the element-type refusal, refused-clean on the whole matrix."""
    _assert_refused(
        ("sum", "--values=" + "[" * 100 + "1" + "]" * 100),
        "carries a non-number element",
    )


def test_the_deep_nest_catch() -> None:
    """sum at a 5000-deep nest — the union assertion (FR-MEM-0501): never a traceback.

    Past the floor versions' C-scanner recursion counter with 5x margin: the
    Found serves either arm (the element-type refusal where the parse completes
    on this platform; the nesting-bound doctrine where RecursionError fires) —
    the union holds at ANY matrix bound, never a pinned depth.
    """
    argv = ("sum", "--values=" + "[" * 5000 + "1" + "]" * 5000)
    proc = _fire(*argv)
    assert proc.returncode == 1, (argv, proc.stdout, proc.stderr)
    assert proc.stdout == b"", (argv, proc.stdout)
    text = proc.stderr.decode("utf-8")
    assert text.startswith("REFUSED\n"), (argv, text)
    assert "\nExpected: " in text, (argv, text)
    assert "\nFound: " in text, (argv, text)
    assert "\nNext-action: " in text, (argv, text)
    assert "Traceback" not in text, (argv, text)
    assert ("carries a non-number element" in text) or (
        "values parseable within the engine's nesting bound" in text
    ), text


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


def test_the_unknown_op_exit_2() -> None:
    """The unknown op — argparse's own exit 2: the usage + "invalid choice" block
    on stderr, stdout byte-empty, NEVER the four-line REFUSED block (SystemExit(2)
    a BaseException, passing the widened try's except Exception uncaught — the
    four-line block reserved to the engine's own ThreePart refusals, never the
    parser's change-your-call lane)."""
    proc = _fire("no-such-op")
    assert proc.returncode == 2, (proc.stdout, proc.stderr)
    assert proc.stdout == b"", (proc.stdout, proc.stderr)
    text = proc.stderr.decode("utf-8")
    assert "usage:" in text, text
    assert "invalid choice" in text, text
    assert "REFUSED" not in text, text


def test_the_no_extra_guard(tmp_path: Path) -> None:
    """The no-extra guard — the mcp seam's exit-2 refusal: a tmp-dir ouncemcp stub
    (its __init__ raising ImportError at import) prepended to PYTHONPATH — shading
    any installed extra, the row deterministic in EITHER environment — the -m
    kepric_calculate.mcp subprocess hitting serve.py's guard: exit 2, the four-line
    REFUSED block on stderr (the REFUSED head + the Expected/Next-action shape,
    the install line named), stdout byte-empty, never a traceback."""
    stub = tmp_path / "ouncemcp"
    stub.mkdir()
    (stub / "__init__.py").write_text("raise ImportError('stub: no extra')\n", encoding="utf-8")
    inherited = os.environ.get("PYTHONPATH", "")
    env = {**os.environ, "PYTHONPATH": str(tmp_path) + (os.pathsep + inherited if inherited else "")}
    proc = subprocess.run(
        [sys.executable, "-m", "kepric_calculate.mcp"], capture_output=True, check=False, env=env
    )
    assert proc.returncode == 2, (proc.stdout, proc.stderr)
    assert proc.stdout == b"", (proc.stdout, proc.stderr)
    text = proc.stderr.decode("utf-8")
    assert text.startswith("REFUSED\n"), text
    assert "\nExpected: the ouncemcp extra (pip install kepric-calculate[mcp])" in text, text
    assert "\nFound: ouncemcp not installed" in text, text
    assert "\nNext-action: pip install kepric-calculate[mcp]" in text, text
    assert "Traceback" not in text, text
