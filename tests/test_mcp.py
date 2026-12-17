"""test_mcp.py — the MCP surface's smoke test: the registration, the census, the
byte-identity across both layers, the refusal doctrine, the wire's honest mapping
(mcp/smoke — durable evidence, the ci workflow's test job the runner).

Purpose: the MCP surface's smoke test — the registration (the module-head import
below: serve.py's import-time registration of the 33 catalog records under the
Trace-return form — U1 answered: the str return refused at registration, TypeError
at ouncemcp/core/server.py:1273; a registration refusal still errors the collection
itself, the first and loudest signal), the census (list_tools' thirty-three definitions),
the byte-identity across both layers (call_tool's extracted line — the Trace
envelope's line member when the payload parses as the model's JSON, the raw text
otherwise — vs run_op's stdout: the identity law held at the line level, the
envelope named), the refusal doctrine (the four lines, engine.py:108-111's shape,
byte-contained — and, where the result's native shape allows, the wrapper's
chrome named: U3 answered (the port/kat receipt) — the "[ouncemcp] Invalid
input: " prefix added, the newlines flattened, the content never redacted
on this alphanumeric lane; the path lane's Found operand token-redacted at
the wire, the regression lane the 0.2.0 backlog); the
escape envelope (security/hardening): the engine's uncaught big-integer classes
caught at the seam's dispatch boundary — kepric_factorial with n='2000' (wave
1's receipt: the 5736-digit result over the 4300-digit int-to-str cap),
isError True, the composed doctrine contained line-by-line (the class named,
the emission range and the int64 bounds named), the wrapper's chrome as to
every InvalidInput, and never a traceback; the int64-bound lane (the same
catch's second class, amendment #84's carried rider, smoked this sitting):
kepric_factorial with n='99999999999999999999' (math.factorial's huge-int guard
raising OverflowError at the CLI — the raw class the blind walk watched leak),
converted at the seam, the doctrine contained at the same budget-priced head
form; the README's tool-name line (amendment #86's rider): the 33 kepric_<op>
names parsed from the README's MCP-section line, set-equal the live catalog's
tool_names — doc == disk, no second hardcoded list (content-in-configuration;
the count's pin (33) riding the census test); the wire's honest mapping (the
seam rows — the wire act's deleted one-off made durable, Q-refusal-error-split's
ruled C): the repair lane pinned at the CATEGORY (exit 1's refusal through
call_tool -> the failure meta's category 'validation', InvalidInput's caste —
the doctrine containment already the standing rows'), exit 3's ERROR envelope
through the OunceError base pinned at the internal category with retryable False
(the escalate lane — refusals retry with the repair, errors escalate; a planted
handler crash through the engine's total guard, monkeypatched in-memory and
undone at teardown), the seam's widened catch (a planted engine_main crash
escaping run_op -> the internal category, the guard's envelope shape, the chain
severed), and the drift lane (a planted engine_main returning 2 -> the internal
category, the latent drift named in the envelope — the else branch held honest
at the planted exit).
Refuses when: any assertion fails — the smoke's failure the honest datum (U1/U3
surfacing; the unpinned shapes answering empirically at the run, never assumed here).
Re-run: the test wrapper (pytest).
Touches: nothing written — read-only assertions over the born modules + the
README's tool-name line (read, never written); the seam rows' planted faults ride
pytest's monkeypatch in-memory (undone at teardown — never disk).
Provenance: the mcp stage — the smoke packet (mcp/smoke), the pinned corpus at
.plans/ideation/2026-11-27-kepric-calculate-release/.junro/evidence/Q-mcp-surface/
ouncemcp-corpus.md, the build's reports; the U1 adaptation (mcp/build) — the Trace
envelope priced, the extraction sharpened; the escape envelope's coverage —
packet security/hardening (2026-11-28), wave 1's blind-walk receipt (the
big-integer finding); the ci stage's composition — packet ci/workflow
(2026-11-28), the two pins (amendment #86's rider; the int64-bound lane the
class amendment #84 carried): the README-equality pin + the OverflowError lane;
the seam rows (error-split/seam-rows, 2026-11-29) — Q-refusal-error-split's
ruled C, point 6: the wire act's deleted one-off made durable.
"""

from __future__ import annotations

import asyncio
import json
import re
from pathlib import Path
from typing import cast

import pytest

# The registration fires HERE — serve.py's import-time registration of the 33 catalog
# records under the Trace-return form (U1 answered: the str return refused at
# registration, TypeError at ouncemcp/core/server.py:1273 — the (d)-fallback composed;
# any future registration refusal still errors the collection itself — the smoke's
# first and loudest signal).
from kepric_calculate import engine
from kepric_calculate.mcp import catalog
from kepric_calculate.mcp.catalog import CATALOG, run_op
from kepric_calculate.mcp.serve import server as mcp_server

# The known-correct trace line — hardcoded, never computed-with (the KAT's own
# discipline): add a=2 b=3, the single emit form (engine.py:172's json.dumps at its
# defaults), print's trailing newline riding run_op's captured stdout byte-verbatim.
_ADD_TRACE_STDOUT = '{"op": "add", "args": {"a": "2", "b": "3"}, "result": 5}\n'

# The known-correct refusal block — hardcoded from the born engine's own bytes
# (engine.py:108-111's _refuse shape carrying :220-226's _refuse_operand text): add
# a='abc' b='3', the doctrine's four lines, each newline-terminated.
_REFUSAL_STDERR = (
    "REFUSED\n"
    "Expected: a as a number (as a string) — the type contract\n"
    "Found: a='abc' — a non-numeric string (prose, not a number)\n"
    "Next-action: pass a as a number — arithmetic and counting only, never prose\n"
)

# The wrapper's chrome — U3's empirical answer (the port/kat receipt's run):
# OunceMCP wraps the engine's refusal with this prefix, the doctrine's
# newlines flattened; the content never redacted on this alphanumeric lane
# (the envelope carries the bytes, the wrapper adds its chrome); the path
# lane's Found operand token-redacted at the wire, the regression lane the
# 0.2.0 backlog.
_WRAPPER_PREFIX = "[ouncemcp] Invalid input: "

# The escape envelope's door doctrine — byte-mirrored from the cured engine
# (engine.py's _refuse_doomed, Q-COST-GUARD's pre-gate, 2026-11-28): the
# doomed input refused BEFORE the compute, the parenthesized Expected form
# naming both bounds (the 4300-digit emission cap, the int64 argument
# bounds); Found riding the pre-gate's own estimate at the doomed input
# (this row the emission-cap lane's — n='2000' at an estimated 5.7e+03
# digits; the int64 lane's own row, n='99999999999999999999' at an estimated
# 2e+21 digits, priced in that test); the log-space lane the engine's own
# guidance. The seam's composed message (serve.py's catch) stays
# byte-distinct — the defense-in-depth backstop behind the door, correct as
# born; the wrapper's shaper may still trim over-budget messages, the
# tests' assertions riding the untrimmed heads.
_ESCAPE_ENVELOPE_LINES = (
    "REFUSED",
    "Expected: a result within the representable emission range (the 4300-digit "
    "cap and the int64 argument bounds)",
    "Found: n='2000' — the factorial's result carries an estimated 5.7e+03 "
    "digits, past the 4300-digit emission cap",
    "Next-action: the log-space lane (log-factorial/log-combination) or the "
    "smaller argument",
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


def _ounce_meta(result: object) -> dict[str, object]:
    """Ounce-meta read — the result's "ouncemcp" meta member, the empty dict on a miss.

    Purpose: read the wire's failure metadata from a call_tool result generically —
    the result's `meta` attribute, then its "ouncemcp" member (Failure.to_result's
    envelope: the category and the retryable flag the seam rows pin — errors.py:373-378
    at the pinned ouncemcp 1.0.0rc3); the empty dict when neither carries it (a
    missing member reads None and the category assertions fail loud — the honest
    divergence).
    Refuses when: never — the empty-dict-on-miss the shape's honest answer.
    Re-run: deterministic — the same result object, the same dict.
    Touches: the result object, read-only.
    Provenance: the seam rows (error-split/seam-rows, 2026-11-29) — the wire's
    honest mapping pinned at the category level (classify() -> Failure.to_result()
    -> the meta member; Q-refusal-error-split's ruled C, point 6).
    """
    meta = getattr(result, "meta", None)
    if isinstance(meta, dict):
        member = cast("dict[str, object]", meta).get("ouncemcp")
        if isinstance(member, dict):
            return cast("dict[str, object]", member)
    return {}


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
    byte-equal to the hardcoded block (the four lines, engine.py:108-111's shape),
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
    added, the newlines flattened, the content never redacted on this
    alphanumeric lane — the envelope carries the bytes, the wrapper adds its
    chrome; the path lane's Found operand token-redacted at the wire, the
    regression lane the 0.2.0 backlog)."""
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
        # the content never redacted on this alphanumeric lane (a='abc' the
        # scope this test pins). The path lane's redaction confirmed at the
        # wire — the Found operand token-redacted (/etc/passwd → <path>) —
        # the regression lane the 0.2.0 backlog. The strict branch prices
        # that reality: the containment loop above the unmangled carriage
        # (each doctrine line's text — the newlines named as flattened, not
        # the raw bytes),
        # the wrapper's stable chrome asserted here; the raw byte-equality
        # the chrome breaks (run_op's stderr bytes pinned at
        # test_add_refusal_doctrine_bytes) — the carriage never weakened.
        assert message.startswith(_WRAPPER_PREFIX)


def test_call_tool_operand_token_redaction() -> None:
    """Test the operand-token redaction class at the seam — the U3 arc's datum
    pinned per the class: a path-like or URL-like operand in the REFUSED block's
    Found line token-redacted at the wire, '/etc/passwd' → '<path>' and
    'https://example.com' → '<url>' (kepric_add's a operand — the two traced
    pattern classes the smoke's existing containment never covered: a='abc'
    matching no redaction pattern, that alphanumeric lane's scope standing at
    test_call_tool_refusal_doctrine). The redaction is FRAMEWORK-OWNED, running
    inside OunceMCP's classify (redact() at ouncemcp/core/errors.py, the URL
    and PATH patterns), outside our package — the engine's bytes intact
    underneath (run_op's stderr the unmangled carriage, the engine-layer bytes
    pinned at test_add_refusal_doctrine_bytes). The lane is ERROR-ONLY: the
    success lane never redacted — the smoke's identity tests proving it (the
    trace line rides the wire byte-verbatim; only the REFUSED block's message
    passes through redact); the upstream ask (the doctrine's byte-verbatim
    carriage through the wire) rides the 1.0 watch — OunceMCP pinned at
    1.0.0rc3. Both calls isError True; the extracted message asserting per
    case: the Expected head (REFUSED + the type-contract line), the TOKEN form
    PRESENT — the redaction's receipt, the token standing exactly where the
    operand stood in the Found line, the raw operand REMOVED by the framework
    (never in the message), the doctrine's non-redacted parts carried (the
    Found tail, the full Next-action line), and never a traceback."""
    for operand, token in (("/etc/passwd", "<path>"), ("https://example.com", "<url>")):
        result = asyncio.run(mcp_server.call_tool("kepric_add", {"a": operand, "b": "3"}))
        assert _error_flag(result) is True
        message, native_shape = _extract_text(result)
        # The doctrine's non-redacted parts, byte-contained at the wire (the
        # framework's redact flattens the newlines; the lines' text intact):
        assert "REFUSED" in message
        assert "Expected: a as a number (as a string) — the type contract" in message
        # The redaction's receipt — the token standing exactly where the
        # operand stood (the quotes and the tail the engine's own bytes), the
        # raw operand removed by the framework:
        assert f"Found: a='{token}' — a non-numeric string (prose, not a number)" in message
        assert operand not in message
        assert "Next-action: pass a as a number — arithmetic and counting only, never prose" in message
        assert "Traceback (most recent call last)" not in message
        if native_shape:
            assert message.startswith(_WRAPPER_PREFIX)


def test_call_tool_factorial_escape_envelope() -> None:
    """Test the escape envelope at the seam — kepric_factorial with n='2000'
    (wave 1's receipt: the 5736-digit result over the 4300-digit int-to-str cap
    once escaping the engine's doctrine as a raw ValueError at _emit's
    json.dumps — the cured engine now refuses at the door, Q-COST-GUARD's
    pre-gate pricing the result at an estimated 5.7e+03 digits BEFORE the
    compute): the engine's own doctrine the front line, the seam's catch
    (serve.py's (ValueError, OverflowError) clause) the defense-in-depth
    backstop that never fires for this lane — the belt still correct as born,
    this test proving the envelope's outer shape: isError True through
    call_tool, the door's doctrine contained at the budget's price (the
    parenthesized Expected form naming both bounds; the estimated-digits
    Found; the log-space Next-action at its stable head — the wrapper's
    shaper trims over-budget messages at its token budget, the datum and the
    pricing below), the wrapper's chrome as to every InvalidInput — the
    envelope law unchanged — and never a traceback (the walk receipt's leak:
    host paths in a raw stack)."""
    result = asyncio.run(mcp_server.call_tool("kepric_factorial", {"n": "2000"}))
    assert _error_flag(result) is True
    message, native_shape = _extract_text(result)
    # The budget-chrome datum (this sitting's receipt bytes, priced
    # first-hand): OunceMCP's shaper trims over-budget error messages at its
    # token budget — the `…` single char its trim mark (long strings first;
    # error messages shaped the same). This lane's message ends '...the
    # log-space lane (log-factorial/log-combination) or the…' — the trim
    # inside 'smaller argument', past the closed paren. The containment law
    # priced at the head, never a weakened claim, a priced one: REFUSED, the
    # parenthesized Expected and the estimated-digits Found carried in full
    # (the trim the only cut, at the message's tail — far past their lines),
    # Next-action at its stable head through the closed paren
    # '(log-factorial/log-combination)' — the clean token boundary, the trim
    # safely after it. The full doctrine byte-mirrored in
    # _ESCAPE_ENVELOPE_LINES (the constant stays — the record of the door's
    # refusal); the assertions ride the budget's reality.
    assert "REFUSED" in message
    assert (
        "Expected: a result within the representable emission range "
        "(the 4300-digit cap and the int64 argument bounds)" in message
    )
    assert (
        "Found: n='2000' — the factorial's result carries an estimated "
        "5.7e+03 digits, past the 4300-digit emission cap" in message
    )
    assert "Next-action: the log-space lane (log-factorial/log-combination)" in message
    assert "Traceback (most recent call last)" not in message
    if native_shape:
        assert message.startswith(_WRAPPER_PREFIX)


def test_call_tool_factorial_int64_escape_envelope() -> None:
    """Test the escape envelope's second lane at the seam — kepric_factorial with
    n='99999999999999999999' (the int64-bound class: math.factorial's huge-int guard
    — OverflowError past 9223372036854775807, the raw traceback the blind walk
    watched leak — never raised anymore: the cured engine's pre-gate prices
    this input at an estimated 2e+21 digits and refuses at the door BEFORE the
    compute; the engine's own doctrine the front line, the seam's same catch
    the defense-in-depth backstop, this lane's own row): isError True through
    call_tool, the door's doctrine contained at the budget's price — the same
    head form as the emission-cap lane (REFUSED; the full parenthesized
    Expected line; the estimated-digits Found at this input, priced
    first-hand this sitting; and Next-action at its stable head through
    '(log-factorial/' — this lane's longer n echo moving the trim inside
    'log-combination', the same cut as the budget-chrome datum), the
    wrapper's chrome as to every InvalidInput, and never a traceback."""
    result = asyncio.run(mcp_server.call_tool("kepric_factorial", {"n": "99999999999999999999"}))
    assert _error_flag(result) is True
    message, native_shape = _extract_text(result)
    assert "REFUSED" in message
    assert (
        "Expected: a result within the representable emission range "
        "(the 4300-digit cap and the int64 argument bounds)" in message
    )
    assert (
        "Found: n='99999999999999999999' — the factorial's result carries "
        "an estimated 2e+21 digits, past the 4300-digit emission cap" in message
    )
    assert "Next-action: the log-space lane (log-factorial/" in message
    assert "Traceback (most recent call last)" not in message
    if native_shape:
        assert message.startswith(_WRAPPER_PREFIX)


def test_call_tool_refusal_category_validation() -> None:
    """Test the repair lane's category at the seam — kepric_divide with b='0'
    (the wire act's one-off input: run_op's exit-1 refusal, the divide-by-zero
    doctrine) through call_tool: isError True (the standing rows' pin, restated
    for the row's self-containment) and the failure meta's category 'validation'
    — the UNPINNED half of the repair lane (InvalidInput's caste, ouncemcp's
    InvalidInput carrying category 'validation', errors.py:87-90 at the pinned
    1.0.0rc3): refusals retry with the repair, the category the flag that says
    so."""
    exit_code, _, _ = run_op("divide", {"a": "1", "b": "0"})
    assert exit_code == 1
    result = asyncio.run(mcp_server.call_tool("kepric_divide", {"a": "1", "b": "0"}))
    assert _error_flag(result) is True
    assert _ounce_meta(result).get("category") == "validation"


def test_call_tool_exit_3_internal_category(monkeypatch: pytest.MonkeyPatch) -> None:
    """Test the system-fault lane at the seam — a planted handler crash through the
    engine's guard: engine._cmd_divide monkeypatched to raise TypeError (the
    in-memory plant, undone at teardown), kepric_divide under a model-valid call —
    the engine's total guard (engine.py:1565-1566) renders the four-line ERROR
    envelope (_error, engine.py:114-126) and exits 3, run_op returning
    (3, '', the block), the wire raising OunceError(stderr) at serve.py:254-259:
    through call_tool isError True, the failure meta's category 'internal' (the
    OunceError base the internal category's raisable vessel — no dedicated
    subclass exists, verified against the pinned ouncemcp 1.0.0rc3) with
    retryable False (RETRYABLE = {rate_limit, transient} — errors escalate,
    never blind-retry), and the guard's ERROR block in the envelope (the
    framework's redact flattening the newlines and token-redacting the issues
    URL; the lines' heads contained)."""
    def raise_unruled_crash(args: object) -> int:
        raise TypeError("the unruled crash")

    monkeypatch.setattr(engine, "_cmd_divide", raise_unruled_crash)
    exit_code, stdout_text, stderr_text = run_op("divide", {"a": "6", "b": "3"})
    assert exit_code == 3
    assert stdout_text == ""
    assert stderr_text.startswith("ERROR\n")
    assert "Found: TypeError: the unruled crash" in stderr_text
    result = asyncio.run(mcp_server.call_tool("kepric_divide", {"a": "6", "b": "3"}))
    assert _error_flag(result) is True
    meta = _ounce_meta(result)
    assert meta.get("category") == "internal"
    assert meta.get("retryable") is False
    message, _ = _extract_text(result)
    assert "ERROR" in message
    assert (
        "Expected: the engine's own contract to hold (never the caller's input's fault)" in message
    )
    assert "Found: TypeError: the unruled crash" in message
    assert "Next-action: report at the repo's issues" in message


def test_call_tool_seam_escape_internal_category(monkeypatch: pytest.MonkeyPatch) -> None:
    """Test the seam's widened catch at the wire — catalog.engine_main monkeypatched
    to raise TypeError (the in-memory plant, undone at teardown): the crash escapes
    run_op past the engine's own guard, and the handler's widened catch (except
    Exception, matched to the guard — serve.py:226) converts it to the
    system-fault lane — through call_tool isError True, the failure meta's
    category 'internal', and the seam-composed ERROR block in the envelope (the
    guard's envelope shape, serve.py:240-249, the chain severed from None — the
    traceback never reaching the surface)."""
    def raise_seam_crash(argv: list[str] | None = None) -> int:
        raise TypeError("the seam's own crash")

    monkeypatch.setattr(catalog, "engine_main", raise_seam_crash)
    result = asyncio.run(mcp_server.call_tool("kepric_divide", {"a": "6", "b": "3"}))
    assert _error_flag(result) is True
    assert _ounce_meta(result).get("category") == "internal"
    message, _ = _extract_text(result)
    assert "ERROR" in message
    assert (
        "Expected: the engine's own contract to hold (never the caller's input's fault)" in message
    )
    assert "Found: TypeError: the seam's own crash" in message
    assert "Next-action: report at the repo's issues" in message


def test_call_tool_drift_lane_internal_category(monkeypatch: pytest.MonkeyPatch) -> None:
    """Test the drift lane at the wire — catalog.engine_main monkeypatched to
    return 2 (the in-memory plant, undone at teardown): the else branch
    (serve.py:267-276) absorbs the latent drift case into the system-fault caste —
    through call_tool isError True, the failure meta's category 'internal', and
    the drift named in the envelope: 'exit 2 on a model-valid call — the seam's
    latent drift case' (the Found line), never the parser's change-your-call
    usage block; unreachable-by-construction today (the input model and the
    parser walk the same table in the same process — model-valid input implies
    parser-valid argv), the row holding the branch honest at the planted exit."""
    def return_drift_exit(argv: list[str] | None = None) -> int:
        return 2

    monkeypatch.setattr(catalog, "engine_main", return_drift_exit)
    result = asyncio.run(mcp_server.call_tool("kepric_divide", {"a": "6", "b": "3"}))
    assert _error_flag(result) is True
    assert _ounce_meta(result).get("category") == "internal"
    message, _ = _extract_text(result)
    assert "ERROR" in message
    assert "Expected: a model-valid call to land in the wire's lanes" in message
    assert "Found: exit 2 on a model-valid call — the seam's latent drift case" in message


def test_list_tools_census() -> None:
    """Test the registration's census — list_tools' thirty-three definitions (the 33-op
    law; discovery='direct' the ruled client-visible shape)."""
    tools = asyncio.run(mcp_server.list_tools())
    assert len(tools) == 33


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


def test_readme_tool_names_equal_catalog() -> None:
    """Test the README's tool-name line against the live catalog — set equality,
    the doc == disk law (amendment #86's rider): the 33 kepric_<op> names parsed
    from the README's MCP-section line (README.md:82 at this sitting; the marker
    'census-checked at 33:' the line's anchor — exactly one line carries it),
    the names set-equal the live catalog's tool_names. NO second hardcoded list
    (content-in-configuration: the enumeration in ONE place, the README; this
    test holds doc == disk); the count's pin (33) rides the census test above —
    the set equality catches the rename class a count-only pin misses."""
    readme = Path(__file__).resolve().parent.parent / "README.md"
    marker = "census-checked at 33:"
    name_lines = [line for line in readme.read_text(encoding="utf-8").splitlines() if marker in line]
    assert len(name_lines) == 1, "expected exactly one tool-name line carrying the census marker"
    enumeration = name_lines[0].split(marker, 1)[1]
    readme_names = set(re.findall(r"kepric_[a-z0-9_]+", enumeration))
    catalog_names = {record["tool_name"] for record in CATALOG}
    assert readme_names == catalog_names, "the README's tool-name line diverged from the live catalog (doc != disk)"
