<!-- The mcp/design build plan (suisen's composition, 2026-11-27) — carried verbatim from the packet's report; the ruled shape into the build plan, the fetch's seams named. -->

# mcp/design — the build plan (the ruled shape composed)

## (a) The server's home
The package dir `src/kepric_calculate/mcp/`, four modules. The surface carries the tree's ONLY optional dependency — the import surface separable from the core (the core never imports the subpackage; the subpackage's `__init__` owns the doctrine-shaped ImportError guard naming `pip install kepric-calculate[mcp]`). The held fallback swaps as a sibling, never a rewrite. The `-m` form needs the dir.

## (b) The generation — runtime introspection
The walk over the subparser table (engine.py:1089-1216) rendering at startup: no generator, no regen step, no checked-in artifact to go silently stale — content-in-data at its purest. Codegen's reviewability bought back at mcp/verify (the rendered 30-schema catalog printed for review — inspectable, never a second source). THE SEAMS: the walk reads argparse privates (stable in practice, scoped to the floor matrix {3.11-3.14}, the census check failing loud at startup on drift); the three enum constraints (--form, --sided) carry no argparse choices (the doctrine owns them at runtime — adding choices= would regress refusals into argparse usage) so the catalog carries a 3-entry enum side-table, census-checked; the walk emits a NEUTRAL catalog of plain records (tool_name, op, description, inputSchema, handler) — the framework meets one adapter boundary, not 30 registrations; the schemas type every flag `string` (the engine's own type contract mirrored — numbers as strings, the engine's parsing owning validation).

## (c) The tool naming
The prefixed `kepric_<op>` forms, hyphens normalized (`kepric_add`, `kepric_binom_test`, `kepric_derive_seed`). MCP tools sit in the client's FLAT catalog beside other servers' — bare `add`/`mean` collide with every calculator server, the collision's behavior the client's never ours; the prefix costs the provenance NOTHING (the trace line's `op` field stays the engine's bare name; the dispatch by record lookup, no string surgery).

## (d) The trace line as the output
The trace line VERBATIM as the string content body: the provenance-inseparable law at its purest; the determinism byte-exact at the surface (the replay guarantee). The adapter returns the STRING so the framework cannot re-derive structured content — never a dict to re-serialize; the hybrid's second channel priced out (drift risk for zero gain — the line already JSON the agent quotes verbatim).

## (e) The refusal doctrine as the error
NO REAL FORK: isError true + the message the doctrine block VERBATIM (REFUSED / Expected / Found / Next-action, engine.py:86-89's exact lines captured from stderr). The one real fork was the substrate: IN-PROCESS DISPATCH — the handler builds argv, calls the engine's own `main(argv)` (engine.py:1220-1224) under redirect_stdout/redirect_stderr; exit 0 → the content, exit 1 → isError with the captured block — the EXACT shipped parse path (byte-identical refusals), no spawn latency per call (subprocess ~30-100ms startup priced out; direct handler calls bypassing the shipped coercion path priced out). The exit-2 tail caught and converted — never a traceback, stdout byte-empty on every refusal (engine.py:34-36's law held at the new surface).

## (f) The entry points
Both forms: `[project.scripts] kepric-calculate-mcp = "kepric_calculate.mcp.serve:main"` (the script ships with the CORE wheel — per-extra entry points not a PyPI thing — serve.py's import guard making the no-extra invocation a DOCTRINE REFUSAL naming the install line) + `python -m kepric_calculate.mcp` (`mcp/__main__.py` mirroring the package's own form). The [project] line rides the PACKAGING stage (re-sequenced behind mcp-gate green so the distribution shape prices whole).

## (g) The fetch's seams — all four in ONE module (serve.py); the catalog meets the framework as DATA
1. The tool declaration form — explicit registration vs signature-derivation; the adapter absorbs either (the neutral catalog the source, any synthesis mechanical).
2. The server bootstrap — the stdio loop's construction; serve.main() registers the catalog then enters it.
3. The error payload's construction — raised-exception-wrapped vs returned-error-envelope; the doctrine block rides the message verbatim either way — (e) invariant to this seam.
4. The result envelope — text vs text+structured: per (d), the adapter returns the string so the framework cannot re-derive structured content.

THE HONEST FLOOR: if the corpus shows OunceMCP unsuitable (weight, spec drift, the license — the MIT check rides the fetch), the held fallback (the hand-rolled stdio server) swaps serve.py's body — catalog, naming, entry points, envelopes unchanged; the disappointment absorbs at one module.

## The inventory
- `src/kepric_calculate/mcp/__init__.py` — the declarative front (five-field docstring; the core's import graph untouched). FETCH-INDEPENDENT.
- `src/kepric_calculate/mcp/catalog.py` — the introspection walk → the neutral 30-record catalog + the enum side-table + the startup census check. FETCH-INDEPENDENT.
- `src/kepric_calculate/mcp/serve.py` — THE SEAM: the doctrine-guarded ouncemcp import, the adapter, the dispatch, the error payload, main(argv=None). The one file the fetch touches.
- `src/kepric_calculate/mcp/__main__.py` — the -m form (the package's own pattern). FETCH-INDEPENDENT.
- Rides the packaging stage (not this build's files): the [project] table's `mcp = ["ouncemcp"]` extra + the console-script line.
- Verify's evidence (under .junro/evidence/Q-mcp-surface/): the rendered 30-schema catalog (the review artifact) + the byte-identity spot checks.

## The order once the fetch lands
1. catalog.py + __init__.py + __main__.py compose NOW — fetch-independent, the design increment's own product.
2. The fetch hand fires (the pasted docs or the key cure, FR-MEM-0009) → the four seams pinned → serve.py composes against the pinned shapes.
3. mcp/verify — the census green, the byte-identity checks, the schema catalog reviewed.
4. mcp-gate green → the packaging stage composes [project] with the extra + the script (the re-sequenced chain).

THE BUILD'S WHOLE FRAMEWORK RISK: one module behind one fetch.

OPEN POINTS: none material — two minor namings for the convening (the argparse-privates walk blessing; the console-script name) — recommendations stand, the collaborator's call if they want them.
