<!-- The OunceMCP corpus (the fetched citation, 2026-11-27 — the direnv cure landed, the web leg live; the fetches: the docs landing page, the quickstart, the reference index, the testing guide, the OunceServer reference, the GitHub repo README, the raw LICENSE). Carried verbatim where load-bearing; organized by the design's four seams. -->

# The OunceMCP corpus — the pinned authoring shape

## What it is
A Python framework for MCP servers, **built on FastMCP and the official MCP Python SDK**, targeting the MCP 2026-07-28 spec. Status: pre-1.0 (M0-M4 built; the 1.0 API frozen per proposal 0029; release candidates on PyPI; 1.0 ships after an external security review). Every tool definition and result is measured in tokens against budgets; safe writes, approvals, tenant isolation built in. **License: Apache-2.0** (the raw LICENSE fetched verbatim — the supply-chain datum; permissive, dependency-compatible). Install: `pip install ouncemcp`.

## The canonical example (the repo README, verbatim-shaped)
```python
from typing import Annotated
from pydantic import BaseModel, Field
from ouncemcp import Cursor, Detail, Effect, OunceServer, Paginated, ToolContext

server = OunceServer("inventory")

class SearchInput(BaseModel):
    region: str = Field(description="Region, e.g. ap-south-1")
    limit: int = Field(20, ge=1, le=50)
    cursor: str | None = None

@server.tool(name="inventory.search", effect=Effect.READ, deadline_ms=5_000)
async def search(args: SearchInput, ctx: ToolContext) -> SearchResult:
    """Find cloud resources in a region."""
    ...

if __name__ == "__main__":
    server.run()  # stdio; prints a token budget summary to stderr
```

## SEAM 1 — the tool declaration form (PINNED)
`@server.tool(name=..., effect=...)` — **effect is required** (Effect.READ / Effect.WRITE; maps to MCP readOnlyHint/destructiveHint). The handler: "either a single Pydantic model argument (its fields become the tool's top-level arguments) or ordinary keyword arguments, plus an optional ToolContext parameter. It must be annotated to return a Pydantic model, which defines the tool's output schema." Async. The signature-deriving form the design named: typed signatures with Field descriptions — the adapter's 30 synthesized closures fit directly. Reads are parallel-safe by default (EXE-5). Per-tool options include deadline_ms, result_tokens, output_schema ('on'/'off'/'auto').

## SEAM 2 — the server bootstrap (PINNED)
`OunceServer(name, *, instructions=None, version=None, budget=None, ..., discovery='auto', ...)` then `server.run()` — **run() defaults to stdio** ("prints a budget summary to stderr; stdout stays protocol-only"). HTTP transports bind 127.0.0.1 with Host/Origin validation. The stdio convention: hosts start the server themselves (`python server.py` in the MCP host config).

## SEAM 3 — the error payload (PINNED — with a redaction datum named)
"Categorized errors: every failure is one of validation, authentication, permission, not found, rate limit, transient, ambiguous write or internal, with a retryable flag... Raise InvalidInput, NotFound, RateLimited and the other OunceError classes from handlers. Unexpected exceptions are never shown to the model (reference id + log)." **THE REDACTION DATUM: "Messages you write are redacted for URLs, addresses, hostnames, paths and credentials"** — the doctrine block's byte-verbatim law meets the redactor; the engine's refusal blocks (Expected/Found/Next-action) are operand-descriptions mostly, but any redactable token in a Found line would mangle the bytes. THE EMPIRICAL CHECK: mcp/verify's byte-identity on refusals; the doctrine block rides InvalidInput's message; any mangling = the fallback's pricing data.

## SEAM 4 — the result envelope (PINNED — with the str-return unknown named)
"Typed inputs and outputs: Pydantic models in, Pydantic models out, validated both ways." The design's position (d): the adapter returns the trace line as a STRING so the framework cannot re-serialize. **THE UNKNOWN (U1): the tool docstring says "must be annotated to return a Pydantic model"** — whether registration hard-enforces this is unpinned until the build fires. THE BUILD'S ORDER: compose `-> str` first (the design's law — FastMCP underneath accepts str returns as text content); if registration refuses, adapt within the adapter (a Trace model carrying the line — the envelope cost priced honestly) or the held fallback prices. Output schemas toggleable per tool/server ('on'/'off'/'auto').

## The discovery datum (U2 — named)
`discovery='auto'` (default): "sends every tool while the definitions fit Budget.startup_tokens. Above it, the server sends search_tools, describe_tool and call_tool instead (279 tokens whatever the catalog), plus any pinned tools." **30 tool definitions may exceed the default 4,000-token startup budget** (the landing page's example: 297 tokens for 2 tools) — auto would then HIDE the ruled 30-tool catalog behind search meta-tools. THE BUILD'S ANSWER: `discovery="direct"` holds the ruled shape (the client sees all 30); `ouncemcp check server.py` reports the definitions' token state honestly at verify.

## The testing shapes (for mcp/verify)
- `await server.call_tool(name, arguments)` — in-process, "returns the same result a client gets, including _meta.ouncemcp with tokens and error categories" — THE byte-identity instrument.
- `from ouncemcp.testing import as_caller` — verified-caller context for tests.
- `ouncemcp check server.py` — counts definition tokens as the host receives them; fails CI on over-budget or lint; reports the discovery mode and why. **Rides the CI stage** alongside the KAT.
- `from ouncemcp.eval import run_security_suite` — the security catalog probes (CrossTenant, CursorReuse, HandleReplay, SSRFProbe, TokenPassthrough) — priced at the security stage's legs.
- The MCP conformance suite runs via `python -m ouncemcp.eval.conformance` (the official suite; CI at their repo) — a candidate for our CI stage's MCP leg.

## The unknowns carried to the build (named, never silent)
- **U1 the str return**: compose `-> str` first; registration's enforcement unpinned until it fires.
- **U2 the startup budget**: `discovery="direct"` pins the ruled shape; `check` prices the 30 definitions honestly.
- **U3 the redaction**: the doctrine block's bytes vs. the redactor — verify's byte-identity on refusals the instrument; any mangling the fallback's data.
- The API is frozen (proposal 0029) but **pre-1.0**: the extra pins the current release candidate; the version pinned at the packaging stage's uv.lock resolution (the collaborator's hand).

*Fetch provenance: subbusainath.github.io/ouncemcp/ (landing + quickstart + reference index + reference/server + guides/testing) and github.com/subbusainath/ouncemcp (README) + raw LICENSE — 2026-11-27, the web leg live via the direnv cure (FR-MEM-0012 closed in effect by the collaborator's hand).*
