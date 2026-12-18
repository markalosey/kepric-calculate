"""catalog.py — the catalog walk: the engine's subparser table rendered as the neutral 34-tool
MCP catalog (Q-mcp-surface).

Purpose: the catalog walk — the engine's subparser table rendered as the neutral 34-tool
MCP catalog at import time, each record's description the engine's help joined with its
usage-guidance clause (the side-table below — the ouncemcp check's teaching law held at
composition).
Refuses when: the census fails — the table drifted from the 34-op law — the refusal naming
the divergence; a walked op missing from the usage-guidance side-table refuses at the
walk, the drift named.
Re-run: import-time — the walk at every server start.
Touches: the engine's parser table, read-only introspection (the argparse privates —
stable in practice, scoped to the floor matrix {3.12-3.14}, the census the drift guard).
Provenance: the mcp stage's design — content in data, code renders; the usage-guidance
side-table the ci stage's lint cure (packet ci/workflow, 2026-11-28 — the engine
untouched, the guidance an MCP-layer concern).
"""

from __future__ import annotations

import argparse
import contextlib
import io
from collections.abc import Callable
from typing import Protocol, TypedDict

from .. import engine
from ..engine import main as engine_main


class _EnumConstraint(TypedDict):
    """Enum constraint — one op's doctrine-owned flag and its fixed values."""

    flag: str
    values: list[str]


class _InputSchema(TypedDict):
    """Input schema — the JSON-object form the record's flags render into."""

    type: str
    properties: dict[str, dict[str, object]]
    required: list[str]
    additionalProperties: bool


class ToolRecord(TypedDict):
    """Tool record — one op's neutral declaration (the catalog's unit)."""

    tool_name: str
    op: str
    description: str
    inputSchema: _InputSchema
    handler: Callable[[dict[str, str]], tuple[int, str, str]]


class _ChoiceHelp(Protocol):
    """Choice help — one _choices_actions entry's structural type (dest + help)."""

    dest: str
    help: str | None


# The expected tool count — the 34-op law (Q-CALC-1's six arithmetic and counting +
# Q-CALC-EXPANSION's 24 + the 0.4.0 inclusions find-peaks, bootstrap, and sobol + the
# 0.5.0 deepening cubic-spline); the census refuses on divergence.
_EXPECTED_TOOL_COUNT = 34

# The enum side-table — the four constraints the argparse layer deliberately does not
# own: engine.py's --form lines and the --sided and --statistic lines carry no
# choices= (the doctrine owns the alternatives at runtime; choices= would regress
# refusals into argparse usage). Census-checked against the walked schemas.
_ENUMS: dict[str, _EnumConstraint] = {
    "variance": {"flag": "form", "values": ["population", "sample"]},
    "stddev": {"flag": "form", "values": ["population", "sample"]},
    "binom-test": {"flag": "sided", "values": ["two", "one"]},
    "bootstrap": {"flag": "statistic", "values": ["mean", "median"]},
}

# The usage-guidance side-table — one clause per op, keyed by the bare engine name,
# composed from each op's actual contract (the refusals' own vocabulary): when to reach
# for the tool, what to use instead. The CI's ouncemcp check demands the guidance at
# this layer — a description among siblings must carry a guidance token (the
# missing-usage-guidance warning) and at least five whitespace words
# (description-too-short) — and every clause unique keeps the audit's duplicated-text
# rule quiet by construction. The engine ours since the inversion —
# amendment #95, 2026-11-29 — the guidance an MCP-layer concern, composing
# here (packet ci/workflow, 2026-11-28).
_USAGE_GUIDANCE: dict[str, str] = {
    "add": "Use kepric_sum instead when the values arrive as an array.",
    "subtract": "The pairwise difference only — a minus b, never b minus a.",
    "multiply": "Two factors; use kepric_power when one repeats as an exponent.",
    "divide": "The divisor must be nonzero; use only with two numbers.",
    "sum": "Totals only — use kepric_mean when the average is wanted.",
    "count": "Counts elements only, never their values — use kepric_sum for the total.",
    "sqrt": "A nonnegative radicand only — the negative domain refuses.",
    "power": "When the base is e, use kepric_exp instead.",
    "factorial": "Use kepric_log_factorial when n is huge (the emission cap).",
    "combination": "Exact at k <= n; use kepric_log_combination for huge n.",
    "proportion": "The whole must be nonzero; the part may exceed it only as a ratio.",
    "mean": "Outliers skew it — use kepric_median instead.",
    "variance": "Use form sample when the data is a sample; population otherwise.",
    "stddev": "Choose form sample unless the whole population is given.",
    "max": "The upper end; use kepric_min for the least element.",
    "min": "The lower end; use kepric_max for the greatest element.",
    "median": "Robust to outliers — use it instead of kepric_mean when they skew.",
    "quantile": "Keep p in [0, 1] only — the median is the p 0.5 case.",
    "wilson": "A proportion's confidence interval — use when k of n are successes.",
    "binom-test": "Use sided two unless a one-sided hypothesis is tested.",
    "normal-cdf": "The probability below x; use kepric_normal_ppf for the inverse.",
    "normal-ppf": "The inverse of kepric_normal_cdf — use only with q strictly inside (0, 1).",
    "log": "The log-space front door; use only on a positive a.",
    "exp": "The log-space chains' return step; use kepric_power when the base is not e.",
    "log-factorial": "The large-m route — use it instead of kepric_factorial when n is huge.",
    "log-combination": "The far-ladder route — use it when the exact int overflows.",
    "log-beta": "Positive shapes only — the Bayes-factor chain's core term.",
    "chisquare": "Equal-length arrays; the p-value composes stepwise, not here.",
    "shuffle": "The seed is required — use kepric_derive_seed first to derive one from any handle.",
    "derive-seed": "A pure function of the text — use it first, then pass the seed to kepric_shuffle.",
    "find-peaks": "Interior maxima — plateaus and endpoints never qualify; use kepric_max for the global maximum.",
    "bootstrap": "The seeded percentile CI — use kepric_derive_seed for the seed; proportions ride kepric_wilson.",
    "sobol": "Zero entropy by construction — no seed; the deterministic space-filling fill, "
    "kepric_shuffle for seeded permutation.",
    "cubic-spline": "Uniform-grid knots only; the query must lie inside the span — pair "
    "with kepric_find_peaks to name the peaks first.",
}


def run_op(op: str, args: dict[str, str]) -> tuple[int, str, str]:
    """Run the op in-process through the engine's shipped parse path.

    Purpose: the exact shipped parse path (the design's (e)) — argv composed as the CLI
    composes it, [op] + ["--flag=value", ...]; the engine's own main(argv) (engine.py:
    1499-1566) under captured stdout/stderr; returns (exit_code, stdout_text,
    stderr_text) — the closed exit set 0|1|2|3 walked honestly (Q-refusal-error-split,
    ruled C): exit 0's stdout the trace line byte-verbatim, exit 1's stderr the doctrine
    block byte-verbatim (the repair lane), exit 3's stderr the ERROR envelope
    byte-verbatim (the system-fault lane — the engine's total guard, engine.py:114-126
    + 1565-1566), argparse's exit-2 tail caught and converted to the returned code —
    the seam's latent drift case, unreachable-by-construction today (the input model
    and the parser walk the same table in the same process — model-valid input implies
    parser-valid argv): the wire's else lane (serve.py's handler) absorbs it into the
    system-fault caste, never change-your-call (never a traceback; stdout byte-empty on
    every nonzero exit — engine.py:42-44's law held at this surface).
    Refuses when: never here — the engine's own refusals and errors ride through
    verbatim.
    Re-run: deterministic — the same (op, args), the same returned bytes.
    Touches: nothing on disk — stdout and stderr captured in-memory.
    Provenance: the mcp design's (e) — the in-process dispatch (no spawn latency per
    call; the direct-handler bypass priced out); the wire's ruling
    (Q-refusal-error-split, ruled C, 2026-11-29) — the exit-3 distinction and the
    exit-2 tail's latent-drift status truthed here; the caste mapping composed at
    serve.py's handler (this module framework-neutral — the error classes never
    imported here).
    """
    argv = [op] + [f"--{key}={value}" for key, value in args.items()]
    stdout_capture = io.StringIO()
    stderr_capture = io.StringIO()
    with contextlib.redirect_stdout(stdout_capture), contextlib.redirect_stderr(stderr_capture):
        try:
            exit_code = engine_main(argv)
        except SystemExit as tail:  # the exit-2 tail — caught and converted
            exit_code = tail.code if isinstance(tail.code, int) else 2
    return exit_code, stdout_capture.getvalue(), stderr_capture.getvalue()


def _build_thunk(op: str) -> Callable[[dict[str, str]], tuple[int, str, str]]:
    """Build the op's dispatch thunk — the record's handler closing over the in-process run.

    Purpose: the neutral record's handler (the design's (b)) — a closure over the op's
    bare engine name and run_op; the framework meets one adapter boundary, not 34
    registrations; the trace line's op field stays the engine's bare name (the
    dispatch by record, no string surgery).
    Refuses when: never — the closure; the engine's refusals ride through run_op.
    Re-run: deterministic — the same args dict, the same tuple.
    Touches: nothing.
    Provenance: the mcp design's (b)/(c) — the dispatch thunk over the prefixed name.
    """

    def dispatch(args: dict[str, str]) -> tuple[int, str, str]:
        """Dispatch the call through the shared in-process run."""
        return run_op(op, args)

    return dispatch


def _walk() -> list[ToolRecord]:
    """Walk the engine's subparser table into the neutral catalog records.

    Purpose: the generation by runtime introspection (the design's (b)) — build the
    engine's parser (_build_parser, engine.py:1334; the table at :1353-1480), walk the
    subparsers action's _name_parser_map (the subcommand names -> subparsers); per
    subparser, walk its _actions — each action's option_strings (the --flags),
    required (bool), help (the description) — into the record: tool_name
    (kepric_<op>, hyphens normalized), op (the bare name), description (the table's
    own help text, read from the subparsers action's _choices_actions pseudo-helps),
    joined with the op's usage-guidance clause — the side-table above, the ouncemcp
    check's teaching law held at composition),
    inputSchema ({"type": "object", "properties": {flag: {"type": "string",
    "description": help, "enum": values where the side-table owns it}}, "required":
    [the required flags], "additionalProperties": False} — every flag typed string,
    the engine's parsing owning validation), handler (the thunk's closure over the
    in-process run).
    Refuses when: the seam drifted — the engine's builder or the subparsers action
    missing on the built parser (doctrine-shaped, the drift named); a walked op
    missing from the usage-guidance side-table (doctrine-shaped, the drift named);
    the census refuses on the walk's divergences.
    Re-run: deterministic — the same table, the same records (import-time, every
    server start; no generator, no regen step, no checked-in artifact to go
    silently stale — content in data, code renders).
    Touches: the engine's parser table, read-only (the parser built and discarded).
    Provenance: the mcp stage's design (b) — the argparse-privates walk (stable in
    practice, scoped to the floor matrix {3.12-3.14}).
    """
    # The engine seam: the builder reached by name — the deliberate reach the design
    # blessed (the argparse-privates walk's own class), never a symbolic cross-module
    # reference; the seam guarded (a drifted builder refuses doctrine-shaped, never a
    # traceback); the parser the engine's own construction (engine.py:1334).
    build_parser: Callable[[], argparse.ArgumentParser] | None = getattr(
        engine, "_build_parser", None
    )
    if build_parser is None:
        raise RuntimeError(
            "REFUSED\n"
            "Expected: the engine's parser builder (_build_parser, engine.py:1334)\n"
            "Found: no builder on the engine module — the walk's seam drifted\n"
            "Next-action: re-align the walk with the engine's parser construction"
        )
    parser = build_parser()
    # The extraction seam: argparse's add_subparsers stashes the action inside a
    # group — parser._subparsers is the _ArgumentGroup container, the action carrying
    # the table's members inside it — so the walk scans the parser's flat action list
    # for the one action carrying _name_parser_map (argument groups share the
    # parser's _actions; the member carried by the subparsers action alone), pulling
    # the members by name — the same deliberate reach — the census the drift guard.
    name_parser_map: dict[str, argparse.ArgumentParser] | None = None
    choices_actions: list[_ChoiceHelp] | None = None
    for action in parser._actions:
        if hasattr(action, "_name_parser_map"):
            name_parser_map = getattr(action, "_name_parser_map", None)
            choices_actions = getattr(action, "_choices_actions", None)
            break
    if name_parser_map is None or choices_actions is None:
        raise RuntimeError(
            "REFUSED\n"
            "Expected: the engine's subparsers action (engine.py:1351's add_subparsers)\n"
            "Found: no subparsers action on the built parser — the walk's seam drifted\n"
            "Next-action: re-align the walk with the engine's parser construction"
        )
    descriptions = {choice.dest: choice.help for choice in choices_actions}
    records: list[ToolRecord] = []
    for op, sub in name_parser_map.items():
        properties: dict[str, dict[str, object]] = {}
        required: list[str] = []
        constraint = _ENUMS.get(op)
        for action in sub._actions:
            if not action.option_strings or "--help" in action.option_strings:
                continue
            flag = action.option_strings[0].lstrip("-")
            flag_schema: dict[str, object] = {
                "type": "string",
                "description": action.help or "",
            }
            if constraint is not None and constraint["flag"] == flag:
                flag_schema["enum"] = constraint["values"]
            properties[flag] = flag_schema
            if action.required:
                required.append(flag)
        # The description's composition — the engine's help joined with the op's
        # usage-guidance clause (the ouncemcp check's CAP-5 lints cured at this layer:
        # the guidance token present, the five-word floor cleared by construction;
        # the engine ours since the inversion — amendment #95, 2026-11-29 — the
        # guidance an MCP-layer concern).
        guidance = _USAGE_GUIDANCE.get(op)
        if guidance is None:
            raise RuntimeError(
                "REFUSED\n"
                f"Expected: a usage-guidance clause for the walked op '{op}' (the "
                "ouncemcp check's teaching law)\n"
                f"Found: no '{op}' entry in the usage-guidance side-table — the table "
                "drifted from the engine's subparser table\n"
                "Next-action: re-align the usage-guidance side-table with the engine's "
                "subparser table (src/kepric_calculate/engine.py:1353-1480)"
            )
        records.append(
            ToolRecord(
                tool_name="kepric_" + op.replace("-", "_"),
                op=op,
                description=f"{descriptions.get(op) or ''}. {guidance}",
                inputSchema=_InputSchema(
                    type="object",
                    properties=properties,
                    required=required,
                    additionalProperties=False,
                ),
                handler=_build_thunk(op),
            )
        )
    return records


def _census(records: list[ToolRecord]) -> list[ToolRecord]:
    """Census the walk's product — the drift guard, refusing loud on every divergence.

    Purpose: the startup census (the design's (b)) — the count (34 records, the 34-op
    law), the enum side-table's ops and flags resolved against the walked schemas,
    every description non-empty; a divergence refuses doctrine-shaped (REFUSED /
    Expected / Found / Next-action — engine.py:108-111's shape) at import, failing
    loud at server start.
    Refuses when: the count diverges from the 34-op law; a side-table op or flag is
    absent from the walk's product; a description walked empty — the refusal naming
    the divergence.
    Re-run: import-time — once per server start, before any registration.
    Touches: nothing — reads the walk's product only.
    Provenance: the mcp design's (b) — the census the drift guard for the
    argparse-privates walk.
    """
    if len(records) != _EXPECTED_TOOL_COUNT:
        raise RuntimeError(
            "REFUSED\n"
            f"Expected: {_EXPECTED_TOOL_COUNT} catalog records (the 34-op law — Q-CALC-1's "
            "six arithmetic and counting + Q-CALC-EXPANSION's 24 + the find-peaks, bootstrap, "
            "and sobol inclusions + the cubic-spline deepening)\n"
            f"Found: {len(records)} catalog records — the engine's subparser table drifted\n"
            "Next-action: re-align this walk with the engine's subparser table "
            "(src/kepric_calculate/engine.py:1353-1480), or amend the census count under a ruling"
        )
    by_op = {record["op"]: record for record in records}
    for enum_op, constraint in _ENUMS.items():
        if enum_op not in by_op:
            raise RuntimeError(
                "REFUSED\n"
                f"Expected: the enum side-table's op '{enum_op}' among the walked ops\n"
                f"Found: no '{enum_op}' record in the walk's product — the engine's subparser "
                "table drifted\n"
                "Next-action: re-align the enum side-table with the engine's subparser table, "
                "or amend it under a ruling"
            )
        if constraint["flag"] not in by_op[enum_op]["inputSchema"]["properties"]:
            raise RuntimeError(
                "REFUSED\n"
                f"Expected: the enum side-table's flag '{constraint['flag']}' on the walked "
                "'{enum_op}' schema\n"
                f"Found: no '{constraint['flag']}' property — the engine's subparser table "
                "drifted\n"
                "Next-action: re-align the enum side-table with the engine's subparser table, "
                "or amend it under a ruling"
            )
    # Defense-in-depth, unreachable while the walk's guidance guard holds — the description join never empty.
    for record in records:
        if not record["description"]:
            raise RuntimeError(
                "REFUSED\n"
                f"Expected: a non-empty description for the walked op '{record['op']}' (the "
                "subparser's help text)\n"
                "Found: an empty description — the help seam drifted (argparse's "
                "_choices_actions pseudo-helps)\n"
                "Next-action: re-align the walk's description seam with the engine's "
                "subparser table (src/kepric_calculate/engine.py:1353-1480)"
            )
    return records


# The catalog — the walk's census-checked product, built at import (every server start).
CATALOG: list[ToolRecord] = _census(_walk())
