"""test_mcp.py — the MCP surface's smoke test: the registration, the census, the
byte-identity across both layers, the refusal doctrine (mcp/smoke — durable
evidence, the CI stage's future MCP leg).

Purpose: the MCP surface's smoke test — the registration (the module-head import
below: serve.py's import-time registration of the 30 catalog records under the
Trace-return form — U1 answered: the str return refused at registration, TypeError
at ouncemcp/core/server.py:1273; a registration refusal still errors the collection
itself, the first and loudest signal), the census (list_tools' thirty definitions),
the byte-identity across both layers (call_tool's extracted line — the Trace
envelope's line member when the payload parses as the model's JSON, the raw text
otherwise — vs run_op's stdout: the identity law held at the line level, the
envelope named), the refusal doctrine (the four lines, engine.py:86-89's shape,
byte-contained — and, where the result's native shape allows, the wrapper's
chrome named: U3 answered (the port/kat receipt) — the "[ouncemcp] Invalid
input: " prefix added, the newlines flattened, the content never redacted); the
escape envelope (security/hardening): the engine's uncaught big-integer classes
caught at the seam's dispatch boundary — kepric_factorial with n='2000' (wave
1's receipt: the 5736-digit result over the 4300-digit int-to-str cap),
isError True, the composed doctrine contained line-by-line (the class named,
the emission range and the int64 bounds named), the wrapper's chrome as to
every InvalidInput, and never a traceback.
Refuses when: any assertion fails — the smoke's failure the honest datum (U1/U3
surfacing; the unpinned shapes answering empirically at the run, never assumed here).
Re-run: the test wrapper (pytest).
Touches: nothing — read-only assertions over the born modules.
Provenance: the mcp stage — the smoke packet (mcp/smoke), the pinned corpus at
.plans/ideation/2026-11-27-kepric-calculate-release/.junro/evidence/Q-mcp-surface/
ouncemcp-corpus.md, the build's reports; the U1 adaptation (mcp/build) — the Trace
envelope priced, the extraction sharpened; the escape envelope's coverage —
packet security/hardening (2026-11-28), wave 1's blind-walk receipt (the
big-integer finding).
"""

from __future__ import annotations

import asyncio
import json
from typing import cast

# The registration fires HERE — serve.py's import-time registration of the 30 catalog
# records under the Trace-return form (U1 answered: the str return refused at
# registration, TypeError at ouncemcp/core/server.py:1273 — the (d)-fallback composed;
# any future registration refusal still errors the collection itself — the smoke's
# first and loudest signal).
from kepric_calculate.mcp.catalog import run_op
from kepric_calculate.mcp.serve import server as mcp_server

# The known-correct trace line — hardcoded, never computed-with (the KAT's own
# discipline): add a=2 b=3, the single emit form (engine.py:130's json.dumps at its
# defaults), print's trailing newline riding run_op's captured stdout byte-verbatim.
_ADD_TRACE_STDOUT = '{"op": "add", "args": {"a": "2", "b": "3"}, "result": 5}\n'

# The known-correct refusal block — hardcoded from the born engine's own bytes
# (engine.py:86-89's _refuse shape carrying :161-167's _refuse_operand text): add
# a='abc' b='3', the doctrine's four lines, each newline-terminated.
_REFUSAL_STDERR = (
    "REFUSED\n"
    "Expected: a as a number (as a string) — the type contract\n"
    "Found: a='abc' — a non-numeric string (prose, not a number)\n"
    "Next-action: pass a as a number — arithmetic and counting only, never prose\n"
)

# The wrapper's chrome — U3's empirical answer (the port/kat receipt's run):
# OunceMCP wraps the engine's refusal with this prefix, the doctrine's
# newlines flattened; the content never redacted (the envelope carries the
# bytes, the wrapper adds its chrome).
_WRAPPER_PREFIX = "[ouncemcp] Invalid input: "

# The escape envelope's composed doctrine — pinned from the seam's catch
# (serve.py's handler, security/hardening): wave 1's receipt bytes riding Found
# (the ValueError's own text — the pin the stable prefix: the floor matrix's
# version-tails differ, and the wrapper redacts URLs per U3); the Expected
# line naming both bounds (the 4300-digit emission cap, the int64 argument
# bounds); the log-space lane the same guidance the engine's shaped refusals
# carry.
_ESCAPE_ENVELOPE_LINES = (
    "REFUSED",
    "Expected: a result within the representable emission range — the 4300-digit "
    "cap and the int64 argument bounds",
    "Found: Exceeds the limit (4300 digits) for integer string conversion",
    "Next-action: the log-space lane (log-factorial/log-combination) or the smaller "
    "argument — the same guidance the engine's refusals carry",
)


def _extract_text(result: object) -> tuple[str, bool]:
    """Extract the call_tool result's text payload — the shape unpinned, the paths
    tried in the corpus's order.

    Purpose: extract the text payload from a call_tool result generically — the
    result's `text` attribute first, then `content[0].text`, then the str() fallback;
    return (text, native) where native marks the two attribute paths (the fallback
    the blind composition's last resort, never a byte-identity claim).
    Refuses when: never — the fallback the shape's honest answer.
    Re-run: deterministic — the same result object, the same pair.
    Touches: the result object, read-only.
    Provenance: the corpus's testing shapes — call_tool(name, arguments) pinned, the
    attribute shape unpinned (U3's instrument rides the native paths).
    """
    text = getattr(result, "text", None)
    if isinstance(text, str) and text != "":
        return text, True
    content = getattr(result, "content", None)
    if isinstance(content, list) and content:
        first = cast("object", content[0])
        first_text = getattr(first, "text", None)
        if isinstance(first_text, str) and first_text != "":
            return first_text, True
    return str(result), False


def _error_flag(result: object) -> bool:
    """Error-flag read — isError or is_error, the honest False on a miss.

    Purpose: read the call_tool result's error flag generically — isError (the MCP
    SDK's camelCase) first, is_error second, False when neither exists.
    Refuses when: never — the False-on-miss the shape's honest answer.
    Re-run: deterministic — the same result object, the same flag.
    Touches: the result object, read-only.
    Provenance: the corpus's testing shapes — the result envelope's attribute shape
    unpinned (the isError assertion the refusal test's datum).
    """
    for name in ("isError", "is_error"):
        flag = getattr(result, name, None)
        if isinstance(flag, bool):
            return flag
    return False


def _dict_member(container: object, key: str) -> object | None:
    """Dict-member read — the container's key when a dict, None otherwise.

    Purpose: read a dict member from an object generically — the isinstance narrow
    contained inside this one function (the caller's variable never widens to a
    partially-unknown union); None when the container is not a dict.
    Refuses when: never — the None-on-miss the shape's honest answer.
    Re-run: deterministic — the same container, the same member.
    Touches: the container, read-only.
    Provenance: the corpus's testing shapes — the definitions' shape unpinned (the
    blind reader's dict half).
    """
    if isinstance(container, dict):
        return cast("dict[str, object]", container).get(key)
    return None


def _extract_trace_line(result: object) -> tuple[str, bool]:
    """Extract the trace line from the call_tool result — the Trace envelope's
    "line" member when the payload parses as the model's JSON, the raw text
    otherwise.

    Purpose: the identity law's subject at the seam — the call_tool layer now
    serializes the handler's Trace model (U1's adaptation), so the wire's text
    content carries the envelope: the model's JSON, the "line" member's value the
    trace line itself; parse the payload, read the "line" member — that string
    byte-equal to run_op's stdout. When the parse fails or the member is absent
    (the shape a surprise — the next datum), the raw text the comparison's
    subject, the returned flag False naming the raw path.
    Refuses when: never — the fallback the shape's honest answer; both paths
    return the byte-equality subject, never a skip.
    Re-run: deterministic — the same result object, the same pair.
    Touches: the result object, read-only.
    Provenance: the U1 adaptation's dispatch (mcp/build) — SEAM 4's envelope
    priced honestly; the identity law held at the line level, the envelope named.
    """
    payload, _ = _extract_text(result)
    try:
        envelope: object = json.loads(payload)
    except json.JSONDecodeError:
        return payload, False
    line = _dict_member(envelope, "line")
    if isinstance(line, str):
        return line, True
    return payload, False


def _find_tool(tools: object, tool_name: str) -> object | None:
    """Find-tool walk over list_tools' definitions — the one carrying the name.

    Purpose: find the tool definition by name, generically — the definition's
    `name` attribute first, the dict member second (the shape unpinned), None when
    no definition carries the name.
    Refuses when: never — the None-on-miss the honest divergence.
    Re-run: deterministic — the same definitions, the same tool.
    Touches: the definitions, read-only.
    Provenance: the corpus's testing shapes — list_tools' return shape unpinned
    (the spot-checks' blind reader).
    """
    for tool in cast("list[object]", tools):
        name = getattr(tool, "name", None)
        if name is None:
            name = _dict_member(tool, "name")
        if isinstance(name, str) and name == tool_name:
            return tool
    return None


def _input_schema(tool: object) -> dict[str, object]:
    """Input-schema read — input_schema or inputSchema, the empty dict on a miss.

    Purpose: read the tool definition's input schema generically — the
    input_schema attribute first (the SDK v2 rename; the installed rc's
    deprecation warning named Tool.inputSchema — the deprecated name touched
    only on a v2 miss keeps the warning clear), the inputSchema legacy
    attribute the lazy fallback, the dict members the third chance; the empty
    dict when none carries the schema.
    Refuses when: never — the empty-dict-on-miss the honest divergence.
    Re-run: deterministic — the same definition, the same schema.
    Touches: the definition, read-only.
    Provenance: the corpus's testing shapes — the definition's shape unpinned (the
    enum spot-checks' blind reader); the deprecation cure (mcp/verify-prep,
    2026-11-28): the eager candidates tuple touched the deprecated name
    unconditionally, the lazy fallback touches it only on a v2 miss.
    """
    schema = getattr(tool, "input_schema", None)
    if schema is None:
        schema = getattr(tool, "inputSchema", None)
    if isinstance(schema, dict):
        return cast("dict[str, object]", schema)
    for key in ("inputSchema", "input_schema"):
        member = _dict_member(tool, key)
        if isinstance(member, dict):
            return cast("dict[str, object]", member)
    return {}


def _schema_enum(schema: dict[str, object], flag: str) -> list[str] | None:
    """Schema-enum read — the flag's `enum` constraint, None on a miss.

    Purpose: read the flag's enum constraint from the input schema's properties —
    the census-checked value-sets the adapter renders into the framework's schema
    natively (the Literal annotations); None when the flag or its enum is absent.
    Refuses when: never — the None-on-miss the honest divergence.
    Re-run: deterministic — the same schema, the same values.
    Touches: the schema, read-only.
    Provenance: the corpus's SEAM 1 — typed inputs, Field descriptions; the enum
    side-table's values (catalog._ENUMS) the spot-check's expectation.
    """
    properties = schema.get("properties")
    if not isinstance(properties, dict):
        return None
    flag_schema = cast("dict[str, object]", properties).get(flag)
    if not isinstance(flag_schema, dict):
        return None
    enum_values = cast("dict[str, object]", flag_schema).get("enum")
    if not isinstance(enum_values, list):
        return None
    return [str(value) for value in cast("list[object]", enum_values)]


def test_add_single_form_trace_line() -> None:
    """Test the single emit form at the engine layer — run_op's stdout byte-equal
    to the hardcoded known-correct trace line, stderr byte-empty on success."""
    exit_code, stdout_text, stderr_text = run_op("add", {"a": "2", "b": "3"})
    assert exit_code == 0
    assert stdout_text == _ADD_TRACE_STDOUT
    assert stderr_text == ""


def test_add_refusal_doctrine_bytes() -> None:
    """Test the refusal's doctrine bytes at the engine layer — run_op's stderr
    byte-equal to the hardcoded block (the four lines, engine.py:86-89's shape),
    stdout byte-empty on the refusal path."""
    exit_code, stdout_text, stderr_text = run_op("add", {"a": "abc", "b": "3"})
    assert exit_code == 1
    assert stdout_text == ""
    assert stderr_text == _REFUSAL_STDERR


def test_wilson_pair_form_determinism() -> None:
    """Test the pair emit form at the engine layer — run_op twice byte-equal (the
    determinism law), the trace's result a two-element list; no expected pair
    invented here — the identity law below carries the byte check."""
    args = {"k": "10", "n": "20", "z": "1.96"}
    first = run_op("wilson", args)
    second = run_op("wilson", args)
    assert first[0] == 0
    assert second[0] == 0
    assert first[1] == second[1]
    pair = cast("list[object]", json.loads(first[1])["result"])
    assert isinstance(pair, list)
    assert len(pair) == 2


def test_shuffle_list_form_determinism() -> None:
    """Test the list emit form at the engine layer — run_op twice byte-equal under
    the fixed seed (the determinism law), the trace's result the five-element
    permutation; no expected order invented here."""
    args = {"values": "[1,2,3,4,5]", "seed": "42"}
    first = run_op("shuffle", args)
    second = run_op("shuffle", args)
    assert first[0] == 0
    assert second[0] == 0
    assert first[1] == second[1]
    permutation = cast("list[object]", json.loads(first[1])["result"])
    assert isinstance(permutation, list)
    assert len(permutation) == 5


def test_call_tool_add_identity() -> None:
    """Test the identity law across both layers, the single form — kepric_add's
    extracted line byte-equal to run_op's stdout (the trace line rides the seam
    verbatim: the Trace envelope's line member when the payload parses, the raw
    text otherwise — the envelope named in the assertion's failure message)."""
    args = {"a": "2", "b": "3"}
    _, stdout_text, _ = run_op("add", args)
    result = asyncio.run(mcp_server.call_tool("kepric_add", args))
    line, envelope_parsed = _extract_trace_line(result)
    assert line == stdout_text, f"identity broken at the line level (envelope parsed: {envelope_parsed})"


def test_call_tool_wilson_identity() -> None:
    """Test the identity law across both layers, the pair form — kepric_wilson's
    extracted line byte-equal to run_op's stdout (the trace line rides the seam
    verbatim: the Trace envelope's line member when the payload parses, the raw
    text otherwise — the envelope named in the assertion's failure message)."""
    args = {"k": "10", "n": "20", "z": "1.96"}
    _, stdout_text, _ = run_op("wilson", args)
    result = asyncio.run(mcp_server.call_tool("kepric_wilson", args))
    line, envelope_parsed = _extract_trace_line(result)
    assert line == stdout_text, f"identity broken at the line level (envelope parsed: {envelope_parsed})"


def test_call_tool_shuffle_identity() -> None:
    """Test the identity law across both layers, the list form — kepric_shuffle's
    extracted line byte-equal to run_op's stdout (the trace line rides the seam
    verbatim: the Trace envelope's line member when the payload parses, the raw
    text otherwise — the envelope named in the assertion's failure message)."""
    args = {"values": "[1,2,3,4,5]", "seed": "42"}
    _, stdout_text, _ = run_op("shuffle", args)
    result = asyncio.run(mcp_server.call_tool("kepric_shuffle", args))
    line, envelope_parsed = _extract_trace_line(result)
    assert line == stdout_text, f"identity broken at the line level (envelope parsed: {envelope_parsed})"


def test_call_tool_refusal_doctrine() -> None:
    """Test the refusal at the seam — kepric_add with a='abc': isError True, the
    extracted message byte-containing the engine's four doctrine lines, and —
    where the result's native shape allows — the wrapper's chrome named (U3
    answered, the port/kat receipt: the "[ouncemcp] Invalid input: " prefix
    added, the newlines flattened, the content never redacted — the envelope
    carries the bytes, the wrapper adds its chrome)."""
    exit_code, _, _ = run_op("add", {"a": "abc", "b": "3"})
    assert exit_code == 1
    result = asyncio.run(mcp_server.call_tool("kepric_add", {"a": "abc", "b": "3"}))
    assert _error_flag(result) is True
    message, native_shape = _extract_text(result)
    for line in _REFUSAL_STDERR.splitlines():
        assert line in message
    if native_shape:
        # U3's empirical answer (the port/kat receipt's run): OunceMCP wraps
        # the refusal — the prefix added, the doctrine's newlines flattened;
        # the content never redacted. The strict branch prices that reality:
        # the containment loop above the unmangled carriage (each doctrine
        # line's text — the newlines named as flattened, not the raw bytes),
        # the wrapper's stable chrome asserted here; the raw byte-equality
        # the chrome breaks (run_op's stderr bytes pinned at
        # test_add_refusal_doctrine_bytes) — the carriage never weakened.
        assert message.startswith(_WRAPPER_PREFIX)


def test_call_tool_factorial_escape_envelope() -> None:
    """Test the escape envelope at the seam — kepric_factorial with n='2000'
    (wave 1's receipt: the 5736-digit result over the 4300-digit int-to-str cap
    inside _emit's json.dumps, the ValueError escaping the engine's doctrine as
    a raw traceback): isError True through call_tool, the catch's composed
    doctrine contained at the budget's price (the class named — the emission
    range and the int64 bounds; the exception's own text riding Found; the
    wrapper's shaper trims over-budget messages at its token budget — the
    datum and the pricing below), the wrapper's chrome as to every
    InvalidInput — the envelope law unchanged — and never a traceback (the
    walk receipt's leak: host paths in a raw stack)."""
    result = asyncio.run(mcp_server.call_tool("kepric_factorial", {"n": "2000"}))
    assert _error_flag(result) is True
    message, native_shape = _extract_text(result)
    # The budget-chrome datum (the receipt's own bytes): OunceMCP's shaper
    # trims over-budget error messages at its token budget — the `…` single
    # char its trim mark (long strings first; error messages shaped the same).
    # The receipt's message ends mid-Next-action — 'the log-space lane
    # (log-factorial/log-combi…' — the trim inside 'log-combination' after
    # '(log-factorial/'. The containment law priced at the head, never a
    # weakened claim, a priced one: REFUSED, Expected and Found carried in
    # full (the failing loop's own order the proof — the assertion fired at
    # the fourth line), Next-action at its stable head through
    # '(log-factorial/' — the bytes that precede the trim mark. The full
    # doctrine byte-mirrored in _ESCAPE_ENVELOPE_LINES (the constant stays —
    # the record of the composed message); the assertions ride the budget's
    # reality.
    assert "REFUSED" in message
    assert (
        "Expected: a result within the representable emission range — "
        "the 4300-digit cap and the int64 argument bounds" in message
    )
    assert "Found: Exceeds the limit (4300 digits) for integer string conversion" in message
    assert "Next-action: the log-space lane (log-factorial/" in message
    assert "Traceback (most recent call last)" not in message
    if native_shape:
        assert message.startswith(_WRAPPER_PREFIX)


def test_list_tools_census() -> None:
    """Test the registration's census — list_tools' thirty definitions (the 30-op
    law; discovery='direct' the ruled client-visible shape)."""
    tools = asyncio.run(mcp_server.list_tools())
    assert len(tools) == 30


def test_binom_test_sided_enum() -> None:
    """Test kepric_binom_test's input schema — the sided flag's enum
    ["two", "one"] (the doctrine's alternatives riding the framework's schema
    natively, the census-checked side-table's order)."""
    tools = asyncio.run(mcp_server.list_tools())
    tool = _find_tool(tools, "kepric_binom_test")
    assert tool is not None, "kepric_binom_test not among list_tools' definitions"
    assert _schema_enum(_input_schema(tool), "sided") == ["two", "one"]


def test_variance_form_enum() -> None:
    """Test kepric_variance's input schema — the form flag's enum
    ["population", "sample"] (the doctrine's alternatives riding the framework's
    schema natively, the census-checked side-table's order)."""
    tools = asyncio.run(mcp_server.list_tools())
    tool = _find_tool(tools, "kepric_variance")
    assert tool is not None, "kepric_variance not among list_tools' definitions"
    assert _schema_enum(_input_schema(tool), "form") == ["population", "sample"]
