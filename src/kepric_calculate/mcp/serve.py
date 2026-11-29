"""serve.py — the MCP seam: the catalog's 30 records registered as OunceMCP tools over stdio.

Purpose: the MCP seam — the 30 catalog records registered as OunceMCP tools over stdio;
the trace line the tool's output (the Trace envelope's line member — U1 answered: the
str return refused at registration, TypeError at ouncemcp/core/server.py:1273), the
doctrine the error.
Refuses when: the ouncemcp extra absent — the doctrine guard below (exit 2, the install
line named) — or a call's operands invalid — the engine's refusal riding InvalidInput,
the doctrine block the message — or a call escaping the engine uncaught: the
big-integer classes wave 1's blind walk found (the ValueError at the 4300-digit
emission cap inside _emit's json.dumps; the OverflowError at math.factorial's
int64 argument bound), caught at the handler's dispatch boundary and converted
to the same doctrine-shaped InvalidInput — the MCP surface never leaking a
traceback (the engine ours since the inversion — amendment #95, 2026-11-29 —
the CLI surface's cure the 0.2.0 backlog; the seam's catch the
defense-in-depth backstop).
Re-run: python -m kepric_calculate.mcp, or kepric-calculate-mcp (the script landed,
pyproject:80); the no-extra guard's exit-2 refusal unchanged.
Touches: the catalog's records + run_op, read-only; the ouncemcp framework (the extra,
never the core's import graph).
Provenance: the release effort's mcp stage — Q-mcp-surface's rulings, the fetched corpus
at .plans/ideation/2026-11-27-kepric-calculate-release/.junro/evidence/Q-mcp-surface/
ouncemcp-corpus.md, the design's plan; the U1 adaptation (mcp/build) — SEAM 4's
(d)-fallback, the Trace model carrying the line; the escape envelope
(security/hardening, 2026-11-28) — wave 1's overflow receipt (the blind-walk
report's big-integer finding), the catch at the handler's dispatch boundary.
THE U3 DATUM: OunceMCP redacts handler messages for URLs/paths/etc. — the doctrine
block's byte-verbatim law priced at mcp/verify.
"""

# No `from __future__ import annotations` here — deliberate, load-bearing: the framework
# derives each tool's schema from the handler's signature, and the synthesized input
# model rides its parameter annotation as the OBJECT (a PEP-563 string could not
# resolve the factory-local class through the introspection at registration).

import sys
from typing import Any, Literal, cast

from .catalog import CATALOG, ToolRecord, run_op

try:
    from ouncemcp import Effect, InvalidInput, OunceServer

    # FieldInfo from its home module: pydantic 2.14.4 removed it from the top-level
    # exports (the migration __getattr__ the dead end statically, an AttributeError
    # at runtime) — pydantic.fields the canonical home (pydantic.main itself imports
    # it from there under TYPE_CHECKING).
    from pydantic import BaseModel, Field, create_model
    from pydantic.fields import FieldInfo

    # TypeForm rides the guard: typing_extensions travels pydantic's dependency
    # tree (present whenever the extra is) — at module level the bare wheel's
    # import died BEFORE the guard fired (ModuleNotFoundError, exit 1, the doctrine
    # block never reached); inside, the no-extra path reaches REFUSED + exit 2.
    from typing_extensions import TypeForm
except ImportError:
    sys.stderr.write(
        "REFUSED\n"
        "Expected: the ouncemcp extra (pip install kepric-calculate[mcp])\n"
        "Found: ouncemcp not installed\n"
        "Next-action: pip install kepric-calculate[mcp]\n"
    )
    raise SystemExit(2) from None

# The enum annotations — the Literal forms the census-checked side-table's value-sets
# own, keyed by the value-tuple the walked schema carries (catalog._ENUMS rendered into
# each record's inputSchema). typing.Literal is a static form: the dynamic construction
# (Literal[tuple(values)]) is untypeable under the zero-ignore law, so the owned
# value-sets stand composed statically and the lookup refuses loud on a miss — a
# drifted side-table never falls silently to str.
_ENUM_ANNOTATIONS: dict[tuple[str, ...], TypeForm[Any]] = {
    ("population", "sample"): Literal["population", "sample"],
    ("two", "one"): Literal["two", "one"],
}


def _build_input_model(record: ToolRecord) -> type[BaseModel]:
    """Build the record's input model — the pydantic form the walked flags render into.

    Purpose: the adapter's input half — the record's inputSchema properties rendered as
    one create_model call: every flag a required field (the engine's argparse: every
    flag required=True), each field's description the flag's help text, the
    enum-constrained flags annotated Literal so the JSON schema carries the enum
    natively.
    Refuses when: the schema's enum constraint is not among the composed Literal
    annotations — the enum side-table drifted from the adapter's static forms; the
    refusal doctrine-shaped at import, never a silent str fall.
    Re-run: deterministic — the same walked schema, the same model.
    Touches: the record's inputSchema, read-only.
    Provenance: the mcp design's adapter — the record the unit; the corpus's SEAM 1 —
    typed inputs, Field descriptions.
    """
    # The TypeForm alignment — pydantic 2.14's own signature form (its
    # **field_definitions: TypeForm[Any] | tuple[TypeForm[Any], Any]): the
    # annotation objects (the str class, the Literal forms) carried in the
    # typed form the field definitions take.
    fields: dict[str, tuple[TypeForm[Any], FieldInfo]] = {}
    for flag, schema in record["inputSchema"]["properties"].items():
        help_text = cast("str", schema["description"])
        enum_values = cast("list[str] | None", schema.get("enum"))
        if enum_values is None:
            annotation: TypeForm[Any] = str
        else:
            values = tuple(enum_values)
            if values not in _ENUM_ANNOTATIONS:
                raise RuntimeError(
                    "REFUSED\n"
                    f"Expected: the enum constraint {values} among the adapter's composed "
                    "Literal annotations\n"
                    f"Found: no Literal annotation for {values} — the enum side-table "
                    "drifted from the adapter's static forms\n"
                    "Next-action: compose the drifted value-set's Literal annotation "
                    "here under a ruling"
                )
            annotation = _ENUM_ANNOTATIONS[values]
        fields[flag] = (annotation, Field(description=help_text))
    # The typed bridge over pydantic's own signature gap — the family's
    # typed-assertion precedent, never an ignore: the unpacked definitions'
    # keys are open (dict[str, ...]), so the checker binds the values against
    # create_model's every named parameter (__config__, __base__, ...); no
    # typed form excludes the dunder keys from the dict's key space. The
    # fields' typed content stands declared above; the cast the boundary
    # assertion alone.
    return create_model(
        f"{record['op'].replace('-', '_').title().replace('_', '')}Input", **cast("dict[str, Any]", fields)
    )


class Trace(BaseModel):
    """Trace — the tool result's envelope: the engine's stdout carried as the
    line member, the bytes themselves unchanged.

    Purpose: the adapter's output half — OunceMCP enforces the model return at
    registration (U1 answered: the '-> str' form refused, TypeError at
    ouncemcp/core/server.py:1273), so the trace line rides the one member a
    Pydantic return may carry; the string the engine's own stdout byte-verbatim,
    the envelope the only change (SEAM 4's (d)-fallback — the envelope cost
    priced honestly).
    Refuses when: never at composition — a plain required str field, no Detail
    markers (shaping's validate_detail_fields constraint); output_schema left at
    the server default ('on') so the advertised schema is the honest envelope.
    Re-run: deterministic — the same stdout, the same model.
    Touches: the wire's result envelope (the framework's shaping serializes the
    model to JSON), never the line's bytes.
    Provenance: the U1 adaptation's dispatch (mcp/build) — the smoke's second
    receipt; the corpus's SEAM 4 — "a Trace model carrying the line — the
    envelope cost priced honestly".
    """

    line: str = Field(
        description='The trace line {"op","args","result"} verbatim — the provenance '
        "inseparable from the number."
    )


def _register_tool(server: OunceServer, record: ToolRecord) -> None:
    """Register the record as an OunceMCP tool — the model the schema, the handler the seam.

    Purpose: the adapter's registration half — synthesize the record's input model,
    close the async handler over the record (exit 0's stdout the trace line returned
    VERBATIM in the Trace model's line member — U1 answered: the '-> str' form
    refused at registration, TypeError at ouncemcp/core/server.py:1273, the priced
    (d)-fallback composed; any nonzero exit the engine's stderr riding InvalidInput,
    the doctrine block the message; the engine's uncaught escape classes — wave 1's
    finding, the emission-cap ValueError and the int64-bound OverflowError — caught
    at the dispatch boundary and converted to the same doctrine-shaped
    InvalidInput), and hand the handler to server.tool under
    Effect.READ — every op a pure read (shuffle deterministic with its required
    seed).
    Refuses when: never here — the registration; the engine's refusals ride through
    InvalidInput at call time; the uncaught escape classes (ValueError,
    OverflowError) converted doctrine-shaped at the handler's dispatch boundary —
    the MCP surface never leaking a traceback.
    Re-run: deterministic — the same record, the same registration.
    Touches: the server's tool registry (the ouncemcp framework); the record,
    read-only.
    Provenance: the design's registration — the record-driven adapter, the
    corpus's SEAM 1 (the declaration form) and SEAM 4 (the (d)-fallback — U1's
    answer: the model return enforced at registration, the Trace envelope the
    honest price); the escape envelope (security/hardening, 2026-11-28) — wave
    1's receipt, the catch at the handler's dispatch boundary.
    """
    model = _build_input_model(record)

    async def handler(args: BaseModel) -> Trace:
        """Serve one call — the trace line verbatim in the Trace envelope's line
        member on exit 0; the engine's doctrine block the InvalidInput message on
        any refusal; the engine's uncaught escape classes (wave 1's finding: the
        ValueError at the 4300-digit emission cap, the OverflowError at the int64
        argument bound) caught at the dispatch boundary and converted
        doctrine-shaped — the traceback never leaking at the MCP surface (the
        engine ours since the inversion — amendment #95, 2026-11-29 — the
        seam's catch the defense-in-depth backstop; U3's datum: OunceMCP redacts
        handler messages for URLs/paths/etc. — the block's byte-verbatim law
        priced at mcp/verify)."""
        arguments = args.model_dump()
        try:
            exit_code, stdout_text, stderr_text = run_op(record["op"], arguments)
        except (ValueError, OverflowError) as escape:
            # The escape envelope (security/hardening): wave 1's blind-walk
            # receipt — the big-integer hole leaked raw tracebacks with host
            # paths (the 4300-digit cap at _emit's json.dumps; math.factorial's
            # int64 ceiling). The seam converts: the exception's own text
            # riding Found, the chain severed (from None) — the traceback
            # never reaching the surface (the engine ours since the inversion —
            # amendment #95, 2026-11-29 — the CLI's cure the 0.2.0 backlog;
            # the seam's catch the defense-in-depth backstop).
            raise InvalidInput(
                "REFUSED\n"
                "Expected: a result within the representable emission range — "
                "the 4300-digit cap and the int64 argument bounds\n"
                f"Found: {escape}\n"
                "Next-action: the log-space lane (log-factorial/log-combination) "
                "or the smaller argument — the same guidance the engine's refusals "
                "carry\n"
            ) from None
        if exit_code == 0:
            return Trace(line=stdout_text)
        raise InvalidInput(stderr_text)

    # The annotation bridge — load-bearing: the framework derives the tool's schema
    # from the parameter annotation at registration, but a variable is not a legal
    # type expression for the checker (reportInvalidTypeForm), so the def names the
    # BASE statically and this rebind hands the introspection the synthesized
    # model — the same class object a static annotation would carry. The RETURN
    # needs no bridge: Trace a module-level class, statically nameable, the
    # output schema derived from it (ouncemcp's get_type_hints read, server.py:1270).
    handler.__annotations__["args"] = model

    server.tool(
        name=record["tool_name"], effect=Effect.READ, description=record["description"]
    )(handler)


# The bootstrap — U2 composed as discovery="direct": the corpus's auto threshold (the
# startup token budget) would hide the ruled 30-tool catalog behind search meta-tools;
# direct holds the client-visible shape (the client sees all 30).
server = OunceServer("kepric-calculate", discovery="direct")

for record in CATALOG:
    _register_tool(server, record)


def main(argv: list[str] | None = None) -> None:
    """Serve the registered catalog over stdio — the framework's run() entry.

    Purpose: the seam's entry — server.run() (stdio by default: stdout stays
    protocol-only, the budget summary on stderr — the corpus's SEAM 2); the
    signature mirrors the package convention (engine.py's main(argv)) — argv
    unused, the stdio transport owning its channel; run() returns None, so main
    returns None (the -m entry's sys.exit(main()) exiting 0).
    Refuses when: never here — the registered handlers refuse at call time.
    Re-run: python -m kepric_calculate.mcp — once per server process.
    Touches: the stdio transport (the ouncemcp framework's run loop).
    Provenance: the corpus's SEAM 2 — the bootstrap; the design's both-forms
    convention.
    """
    server.run()
