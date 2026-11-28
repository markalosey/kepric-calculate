"""catalog.py — the catalog walk: the engine's subparser table rendered as the neutral 30-tool
MCP catalog (Q-mcp-surface).

Purpose: the catalog walk — the engine's subparser table rendered as the neutral 30-tool
MCP catalog at import time.
Refuses when: the census fails — the table drifted from the 30-op law — the refusal naming
the divergence.
Re-run: import-time — the walk at every server start.
Touches: the engine's parser table, read-only introspection (the argparse privates —
stable in practice, scoped to the floor matrix {3.11-3.14}, the census the drift guard).
Provenance: the mcp stage's design — content in data, code renders.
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


# The expected tool count — the 30-op law (Q-CALC-1's six arithmetic and counting +
# Q-CALC-EXPANSION's 24); the census refuses on divergence.
_EXPECTED_TOOL_COUNT = 30

# The enum side-table — the three constraints the argparse layer deliberately does not
# own: engine.py's --form lines (:1137, :1142) and the --sided line (:1172) carry no
# choices= (the doctrine owns the alternatives at runtime; choices= would regress
# refusals into argparse usage). Census-checked against the walked schemas.
_ENUMS: dict[str, _EnumConstraint] = {
    "variance": {"flag": "form", "values": ["population", "sample"]},
    "stddev": {"flag": "form", "values": ["population", "sample"]},
    "binom-test": {"flag": "sided", "values": ["two", "one"]},
}


def run_op(op: str, args: dict[str, str]) -> tuple[int, str, str]:
    """Run the op in-process through the engine's shipped parse path.

    Purpose: the exact shipped parse path (the design's (e)) — argv composed as the CLI
    composes it, [op] + ["--flag=value", ...]; the engine's own main(argv) (engine.py:
    1220-1224) under captured stdout/stderr; returns (exit_code, stdout_text,
    stderr_text) — exit 0's stdout the trace line byte-verbatim, exit 1's stderr the
    doctrine block byte-verbatim, argparse's exit-2 tail caught and converted to the
    returned code (never a traceback; stdout byte-empty on every refusal — engine.py:
    34-36's law held at this surface).
    Refuses when: never here — the engine's own refusals ride through verbatim.
    Re-run: deterministic — the same (op, args), the same returned bytes.
    Touches: nothing on disk — stdout and stderr captured in-memory.
    Provenance: the mcp design's (e) — the in-process dispatch (no spawn latency per
    call; the direct-handler bypass priced out).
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
    bare engine name and run_op; the framework meets one adapter boundary, not 30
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
    engine's parser (_build_parser, engine.py:1077; the table at :1089-1216), walk the
    subparsers action's _name_parser_map (the subcommand names -> subparsers); per
    subparser, walk its _actions — each action's option_strings (the --flags),
    required (bool), help (the description) — into the record: tool_name
    (kepric_<op>, hyphens normalized), op (the bare name), description (the table's
    own help text, read from the subparsers action's _choices_actions pseudo-helps),
    inputSchema ({"type": "object", "properties": {flag: {"type": "string",
    "description": help, "enum": values where the side-table owns it}}, "required":
    [the required flags], "additionalProperties": False} — every flag typed string,
    the engine's parsing owning validation), handler (the thunk's closure over the
    in-process run).
    Refuses when: the seam drifted — the engine's builder or the subparsers action
    missing on the built parser (doctrine-shaped, the drift named); the census
    refuses on the walk's divergences.
    Re-run: deterministic — the same table, the same records (import-time, every
    server start; no generator, no regen step, no checked-in artifact to go
    silently stale — content in data, code renders).
    Touches: the engine's parser table, read-only (the parser built and discarded).
    Provenance: the mcp stage's design (b) — the argparse-privates walk (stable in
    practice, scoped to the floor matrix {3.11-3.14}).
    """
    # The engine seam: the builder reached by name — the deliberate reach the design
    # blessed (the argparse-privates walk's own class), never a symbolic cross-module
    # reference; the seam guarded (a drifted builder refuses doctrine-shaped, never a
    # traceback); the parser the engine's own construction (engine.py:1077).
    build_parser: Callable[[], argparse.ArgumentParser] | None = getattr(
        engine, "_build_parser", None
    )
    if build_parser is None:
        raise RuntimeError(
            "REFUSED\n"
            "Expected: the engine's parser builder (_build_parser, engine.py:1077)\n"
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
            "Expected: the engine's subparsers action (engine.py:1087's add_subparsers)\n"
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
        records.append(
            ToolRecord(
                tool_name="kepric_" + op.replace("-", "_"),
                op=op,
                description=descriptions.get(op) or "",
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

    Purpose: the startup census (the design's (b)) — the count (30 records, the 30-op
    law), the enum side-table's ops and flags resolved against the walked schemas,
    every description non-empty; a divergence refuses doctrine-shaped (REFUSED /
    Expected / Found / Next-action — engine.py:86-89's shape) at import, failing
    loud at server start.
    Refuses when: the count diverges from the 30-op law; a side-table op or flag is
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
            f"Expected: {_EXPECTED_TOOL_COUNT} catalog records (the 30-op law — Q-CALC-1's "
            "six arithmetic and counting + Q-CALC-EXPANSION's 24)\n"
            f"Found: {len(records)} catalog records — the engine's subparser table drifted\n"
            "Next-action: re-align this walk with the engine's subparser table "
            "(src/kepric_calculate/engine.py:1089-1216), or amend the census count under a ruling"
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
    for record in records:
        if not record["description"]:
            raise RuntimeError(
                "REFUSED\n"
                f"Expected: a non-empty description for the walked op '{record['op']}' (the "
                "subparser's help text)\n"
                "Found: an empty description — the help seam drifted (argparse's "
                "_choices_actions pseudo-helps)\n"
                "Next-action: re-align the walk's description seam with the engine's "
                "subparser table (src/kepric_calculate/engine.py:1089-1216)"
            )
    return records


# The catalog — the walk's census-checked product, built at import (every server start).
CATALOG: list[ToolRecord] = _census(_walk())
