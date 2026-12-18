"""serve.py — the MCP seam: the catalog's 34 records registered as OunceMCP tools over stdio.

Purpose: the MCP seam — the 34 catalog records registered as OunceMCP tools over stdio;
the trace line the tool's output (the Trace envelope's line member — U1 answered: the
str return refused at registration, TypeError at ouncemcp/core/server.py:1273); the
wire's honest mapping — exit 1's doctrine block riding InvalidInput (the repair lane),
exit 3's ERROR envelope riding the internal-categorized OunceError (the system-fault
lane) — the anti-thrash held: refusals retry with the repair, errors escalate.
Refuses when: the ouncemcp extra absent — the doctrine guard below (exit 2, the install
line named) — or a call's operands invalid — the engine's refusal (exit 1) riding
InvalidInput, the doctrine block the message — or a system fault: the engine's ERROR
envelope (exit 3) and the seam's latent drift case (any other exit, unreachable by
construction today) riding the internal-categorized OunceError, the envelope the
message — or a call escaping the engine's total guard uncaught: the widened catch
(except Exception, matched to the guard — engine.py:1565-1566) converting to the same
system-fault lane, the guard's ERROR block shape the message, the chain severed — the
MCP surface never leaking a traceback (the once-escaping big-integer classes — the
emission-cap ValueError, the int64-bound OverflowError — the engine's own refusal lane
since the guard act, engine.py:1548-1558; the engine ours since the inversion —
amendment #95, 2026-11-29 — the seam's catch the defense-in-depth backstop).
Re-run: python -m kepric_calculate.mcp, or kepric-calculate-mcp (the script landed,
pyproject:80); the no-extra guard's exit-2 refusal unchanged.
Touches: the catalog's records + run_op, read-only; the ouncemcp framework (the extra,
never the core's import graph).
Provenance: the release effort's mcp stage — Q-mcp-surface's rulings, the fetched corpus
at .plans/ideation/2026-11-27-kepric-calculate-release/.junro/evidence/Q-mcp-surface/
ouncemcp-corpus.md, the design's plan; the U1 adaptation (mcp/build) — SEAM 4's
(d)-fallback, the Trace model carrying the line; the escape envelope
(security/hardening, 2026-11-28) — wave 1's overflow receipt (the blind-walk
report's big-integer finding), the catch at the handler's dispatch boundary; the
wire (Q-refusal-error-split, ruled C, 2026-11-29) — the honest mapping, the catch
widened to match the guard; the design's Internal the installed reality's OunceError
base (ouncemcp/core/errors.py:67-84 — the internal category's raisable vessel; no
dedicated subclass exists, verified against the pinned 1.0.0rc3).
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
    from ouncemcp import Effect, InvalidInput, OunceError, OunceServer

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
    ("mean", "median"): Literal["mean", "median"],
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
    (d)-fallback composed; the nonzero exits split honestly — exit 1's stderr the
    doctrine block riding InvalidInput (the repair lane, byte-shape unchanged),
    exit 3's stderr the ERROR envelope riding the internal-categorized OunceError
    (the system-fault lane — the design's Internal the OunceError base, the
    internal category's raisable vessel, verified against the pinned ouncemcp
    1.0.0rc3; the envelope the message, the framework's internal category the
    delivery), the else lane the seam's latent drift case absorbed into the same
    system-fault caste (unreachable-by-construction today), and the widened catch
    (except Exception, matched to the guard — engine.py:1565-1566) converting what
    escapes the engine's total guard to the same ERROR block shape, the chain
    severed), and hand the handler to server.tool under Effect.READ — every op a
    pure read (shuffle deterministic with its required seed).
    Refuses when: never here — the registration; the wire refuses at call time —
    exit 1 rides InvalidInput (the engine's own refusals, the once-escaping classes
    included since the guard act — engine.py:1548-1558), exit 3 and the drift else
    ride the internal-categorized OunceError, and an exception escaping the engine's
    total guard rides the widened catch's ERROR block — the MCP surface never leaking
    a traceback.
    Re-run: deterministic — the same record, the same registration.
    Touches: the server's tool registry (the ouncemcp framework); the record,
    read-only.
    Provenance: the design's registration — the record-driven adapter, the
    corpus's SEAM 1 (the declaration form) and SEAM 4 (the (d)-fallback — U1's
    answer: the model return enforced at registration, the Trace envelope the
    honest price); the escape envelope (security/hardening, 2026-11-28) — wave
    1's receipt, the catch at the handler's dispatch boundary; the wire
    (Q-refusal-error-split, ruled C, 2026-11-29) — the honest mapping, the catch
    widened to match the guard.
    """
    model = _build_input_model(record)

    async def handler(args: BaseModel) -> Trace:
        """Serve one call — the wire's honest mapping: exit 0's stdout the trace
        line verbatim in the Trace envelope's line member; exit 1's stderr the
        doctrine block the InvalidInput message (the repair lane, byte-shape
        unchanged); exit 3's stderr the ERROR envelope the OunceError message
        (the system-fault lane — the design's Internal the OunceError base, the
        internal category's raisable vessel; the envelope the message, the
        framework's internal category the delivery: refusals retry with the
        repair, errors escalate); any other exit the seam's latent drift case
        (unreachable-by-construction today — the input model and the parser walk
        the same table in the same process) riding the same system-fault lane,
        the drift named in the guard's ERROR shape, never the parser's
        change-your-call usage block; an exception escaping run_op past the
        engine's total guard caught by the widened catch (except Exception,
        matched to the guard — engine.py:1565-1566) and converted to the same
        ERROR block shape, the chain severed — the traceback never leaking at
        the MCP surface (the once-escaping classes the engine's own refusal
        lane since the guard act — engine.py:1548-1558; the seam's catch the
        defense-in-depth backstop; U3's datum: OunceMCP redacts handler
        messages for URLs/paths/etc. — the bytes' verbatim law priced at
        mcp/verify)."""
        arguments = args.model_dump()
        try:
            exit_code, stdout_text, stderr_text = run_op(record["op"], arguments)
        except Exception as escape:  # the widened catch — matched to the guard (engine.py:1565-1566)
            # The unruled crash past the engine's own total guard — the second
            # layer, defense-in-depth (the once-escaping classes the engine's
            # own refusal lane since the guard act — the emission-cap ValueError
            # and the int64-bound OverflowError refused at engine.py:1548-1558,
            # exit 1, the repair lane; what still escapes here is a system
            # fault). The seam converts to the system-fault lane: the guard's
            # ERROR block shape (engine.py:118-125's envelope) the OunceError
            # message — the design's Internal the real class verified against
            # the pinned ouncemcp 1.0.0rc3: no dedicated subclass exists, the
            # OunceError base the internal category's raisable vessel
            # (ouncemcp/core/errors.py:67-84, category "internal" by default) —
            # the chain severed (from None), the traceback never reaching
            # the surface.
            raise OunceError(
                "ERROR\n"
                "Expected: the engine's own contract to hold (never the caller's "
                "input's fault)\n"
                f"Found: {type(escape).__name__}: {escape}\n"
                "Next-action: report at the repo's issues "
                "(https://github.com/markalosey/kepric-calculate/issues) with this "
                "block + the exact inputs; do not retry (no input change fixes "
                "this)\n"
            ) from None
        if exit_code == 0:
            return Trace(line=stdout_text)
        if exit_code == 1:
            raise InvalidInput(stderr_text)
        if exit_code == 3:
            # The system-fault lane: the engine's ERROR envelope (the total
            # guard's product — engine.py:114-126) the message, the framework's
            # internal category the delivery — the anti-thrash held: refusals
            # retry with the repair, errors escalate.
            raise OunceError(stderr_text)
        # The else lane — the latent drift case, unreachable-by-construction
        # today (the input model and the parser walk the same table in the
        # same process — model-valid input implies parser-valid argv): if
        # drift ever made the parse lane refuse a model-valid call, that is
        # a system fault and rides the system-fault lane — the drift named in
        # the guard's ERROR shape, never the parser's change-your-call usage
        # block riding the message.
        raise OunceError(
            "ERROR\n"
            "Expected: a model-valid call to land in the wire's lanes — exit 0 the trace "
            "line, 1 the refusal block, 3 the ERROR envelope\n"
            f"Found: exit {exit_code} on a model-valid call — the seam's latent drift "
            "case (the parse lane refused what the input model accepted)\n"
            "Next-action: report at the repo's issues "
            "(https://github.com/markalosey/kepric-calculate/issues) with this block + "
            "the exact inputs; do not retry (no input change fixes this)\n"
        )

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
# startup token budget) would hide the ruled 34-tool catalog behind search meta-tools;
# direct holds the client-visible shape (the client sees all 34).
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
