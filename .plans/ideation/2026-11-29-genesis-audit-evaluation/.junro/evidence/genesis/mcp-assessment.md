# THE GOOGLE GENESIS ASSESSMENT — THE MCP LAYER (document two)

<!-- The collaborator's hand, 2026-11-29 (serve.py, catalog.py, and py.typed provided to the assessor). RECORDED VERBATIM — the claim source's own bytes. -->

## 1. Critical Flaws, Fragilities & Contradictions

### A. Reliance on Unverified / Non-Standard MCP Framework (ouncemcp)

• The Reality: Instead of Anthropic's official mcp Python SDK (FastMCP / mcp.server), serve.py imports ouncemcp (from ouncemcp import Effect, InvalidInput, OunceServer) alongside pydantic and typing_extensions.

• The Risk: If ouncemcp is an internal, niche, or unmaintained framework (note the comments referencing internal framework bugs like ouncemcp/core/server.py:1273 and OunceMCP redacts handler messages for URLs/paths/etc.), you inherit a third-party dependency chain with unknown maintenance, security posture, and MCP spec compliance.

• Message Redaction Corruption (THE U3 DATUM): The docstring admits OunceMCP redacts handler messages for URLs/paths/etc.. Because InvalidInput(stderr_text) passes the engine's REFUSED block directly through OunceMCP's error pipeline, the framework actively mutates/redacts the REFUSED text if a user passes an input string resembling a file path or URL (e.g., --a=/etc/passwd or --text=https://example.com), breaking the README's promise of byte-verbatim refusal messages.

### B. Fragile Introspection of Private argparse Internals (catalog.py)

In _walk():

```python
for action in parser._actions:
    if hasattr(action, "_name_parser_map"):
        name_parser_map = getattr(action, "_name_parser_map", None)
        choices_actions = getattr(action, "_choices_actions", None)
```

Use code with caution.

• The Flaw: Rather than defining tools from a clean, declarative data schema and generating both the CLI and MCP schemas from that single source of truth, catalog.py builds the CLI parser and scrapes CPython's private attributes (_build_parser, parser._actions, _name_parser_map, _choices_actions, sub._actions).

• The Risk: Python's argparse private attributes are explicitly excluded from backwards-compatibility guarantees across minor releases (e.g., Python 3.13/3.14 internal refactors). While _census() fails loud on drift, a Python patch update could break MCP server startup entirely.

### C. Context Window Bloat (discovery="direct")

In serve.py:

```python
server = OunceServer("kepric-calculate", discovery="direct")
```

Use code with caution.

• The Flaw: As noted in the comment, OunceMCP normally hides large tool catalogs behind search/discovery meta-tools to protect the LLM's token budget. The author explicitly disabled this (discovery="direct") so all 30 tools (kepric_add, kepric_subtract, ..., kepric_derive_seed) are injected simultaneously into the agent's system prompt.

• The Cost: Injecting 30 verbose tool schemas—every single one wrapping basic operations like a + b and a - b as separate tools—wastes thousands of prompt tokens on every turn and increases tool-selection confusion for the LLM.

### D. Thread-Safety / Concurrency Bug in run_op()

In catalog.py:

```python
with contextlib.redirect_stdout(stdout_capture), contextlib.redirect_stderr(stderr_capture):
    exit_code = engine_main(argv)
```

Use code with caution.

• The Flaw: contextlib.redirect_stdout and redirect_stderr mutate the global sys.stdout and sys.stderr file descriptors across the entire Python process.

• The Risk: handler in serve.py is declared async def handler(...). Although run_op is synchronous and currently blocks the event loop, if ouncemcp ever executes handlers in a thread pool (anyio.to_thread.run_sync), concurrent tool calls will clobber each other's sys.stdout/sys.stderr, cross-contaminating trace lines between concurrent requests or corrupting the MCP stdio transport stream itself.

### E. Dead Code & Architectural Drift

• catalog.py constructs a handler thunk (_build_thunk(op)) on every ToolRecord, yet serve.py completely ignores record["handler"] and calls run_op(record["op"], arguments) directly.

• serve.py wraps run_op in try ... except (ValueError, OverflowError) claiming it catches escapes from engine.py ("wave 1's blind walk found"), even though engine.py's main() already catches (ValueError, OverflowError, RecursionError)—leaving RecursionError unguarded in serve.py if an escape ever occurred.

• Every input parameter in the MCP schema is typed as str (annotation: TypeForm[Any] = str) rather than number or integer. While this preserves raw flag strings in the trace log, it forces the LLM to serialize numbers and JSON arrays as escaped strings inside JSON arguments (double-encoding JSON arrays like "values": "[1, 2, 3]"), increasing syntax errors from the model.

## 2. What Actually Works Well in the MCP Layer

• Graceful Missing-Extra Handling: Importing kepric_calculate.mcp without the [mcp] extra installed cleanly catches ImportError, prints a 4-line REFUSED message to stderr, and exits with code 2 instead of crashing with an ugly ModuleNotFoundError traceback.

• Strict Schema & Drift Guards: _census() and _ENUM_ANNOTATIONS verify at startup that all 30 operations, descriptions, and enum constraints match between catalog.py and serve.py, preventing silent schema mismatches.

• Read-Only Side-Effect Annotation: All 30 tools are registered with effect=Effect.READ, allowing MCP hosts to auto-approve tool calls without prompting the user for write permissions.

## Final Verdict on the MCP Surface

| Layer | Verdict | Key Takeaway |
|---|---|---|
| CLI Engine (calculate.py) | Solid | Clean, zero-dependency, well-guarded pure-stdlib math CLI (aside from binom-test asymmetry/DoS and float precision). |
| MCP Server (serve.py / catalog.py) | Over-engineered & Fragile | Depends on a non-standard ouncemcp framework, scrapes private argparse attributes, uses process-unsafe redirect_stdout, and forces all 30 schemas into context via discovery="direct". |
