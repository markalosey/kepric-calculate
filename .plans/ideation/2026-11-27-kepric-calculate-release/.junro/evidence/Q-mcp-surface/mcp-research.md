<!-- The mcp/research corpus (tansa's pricing, 2026-11-27) — carried verbatim from the packet's return; the OunceMCP fetch leg rides the collaborator's hand (the pasted docs or the key cure, FR-MEM-0009); the corpus appends when the fetch lands. -->

# mcp/research — the MCP surface's framework-independent pricing (tansa, 2026-11-27)

**The reads**: engine.py (1,228 lines, the subparser table :1087-1217); the store's spine (working-note.md:18-25); Q-mcp-surface + its ruling (junro query — status open, one ruling); the route's mcp stage (query status — research→design→build→verify→assess, gate mcp-gate); pyproject.toml (the tools-only form — the release's [project] table holds until mcp-gate green, the sequencing ruling, working-note.md:24).

## LEG 0 — the census (the tool-surface grain's raw material)

**30 ops** (engine.py:13-27 the ruled shape; the table :1087-1216), every one a pure query emitting THE TRACE LINE `{"op","args","result"}` — compact, timestamp-free, raw flag values as sent (:112-131). Three trace forms:
- **Single-object** `_emit` :112-131 — **27 ops**: add/subtract/multiply/divide (`--a --b` :1090-1093); sum/count (`--values`, any JSON array :1101-1102); sqrt (`--a` :1108); power (`--a --b` :1112); factorial (`--n` :1117); combination (`--n --k` :1121); proportion (`--part --whole` :1126); mean (`--values` :1131); variance/stddev (`--values --form` population|sample :1135-1143); max/min/median (`--values` :1145-1155); quantile (`--values --p` in [0,1] :1157-1160); binom-test (`--k --n --p --sided` two|one :1168-1172); normal-cdf (`--x` :1174); normal-ppf (`--q` in (0,1) :1178); log/exp (`--a` :1182, :1186); log-factorial (`--n` :1190); log-combination (`--n --k` :1194); log-beta (`--a --b` :1199); derive-seed (`--text`, blake2b, total :1214).
- **Pair** `_emit_pair` :134-158 — 2 ops, result a 2-element array: wilson → `[lo, hi]` (`--k --n --z` :1162-1165, emitted :720); chisquare → `[statistic, df]` (`--observed --expected` :1204-1207, emitted :1008).
- **List** `_emit_list` :780-795 — 1 op: shuffle → the permuted array, structural, no coercion (`--values --seed`, the seed REQUIRED :1209-1212, emitted :1056).

**The refusal doctrine** — `_refuse` :86-89: `REFUSED / Expected / Found / Next-action` on stderr, stdout byte-empty; exit codes 0/1/2 (:66-67). This block maps to an MCP tool error payload as-is — the refusals teach the route forward, agents included.

## LEG 1 — the tool-surface grain

- **(a) 30 tools, one per op** — discoverability at the schema: the client browses a catalog where each op's required flags, enums (form: population|sample :1137; sided: two|one :1172), and domain guards are a typed input schema. Cost: 30 schemas — but they are **generable from the subparser table** (the table IS data :1089-1216; the tree's own law: content in data, code renders), so no drift tax. Naming surface: 30 names to keep collision-free.
- **(b) the parametric single tool** — the engine's own CLI shape (op as parameter): one schema, and the trace line carries the op anyway (:130 — provenance holds at any grain). Cost: the args object goes generic — the 30 argument shapes collapse into one loose dict, validation shifts from schema discovery to runtime refusals; the agent learns shapes from prose, not types.
- **(c) the hybrid** — high-traffic ops as tools + the parametric escape: covers both, but two maintenance surfaces and a catalog that still under-documents the tail.
- **Conventions' lean**: MCP tools as coarse-grained, well-documented units. Priced against the engine's identity: the trace line IS the provenance — **the grain does not touch the output at all**; the only question is schema-side discoverability vs schema mass.

**RECOMMENDED: (a) — the 30-tool catalog, schemas generated from the subparser table.** Each op is exactly one documented unit (the lean), the guards/enums become machine-readable schema, and the generation route kills the 30-schema maintenance cost. The trace line rides unchanged — (b)'s only true advantage, provenance, is provenance at any grain.

## LEG 2 — the transport

- **(a) stdio** — MCP's default for local servers; the agent spawns the process; JSON over stdin/stdout — the zero-dep affinity and the local-first match (the engine is a CLI; the agent's shape is process-spawning).
- **(b) HTTP/streamable** — the remote deployment shape: a framework-dependency cost plus a network security surface (the security stage is sequenced behind this — route status; a local-first release shouldn't open a listening surface before the security stage runs).
- **Conventions' lean**: stdio for local-first tools.

**RECOMMENDED: (a) stdio.** The package is local-first by construction; HTTP priced as later growth — the OunceMCP corpus will name whether the framework carries it for free at the fetch.

## LEG 3 — the zero-dep fork

The goal line prices as the **engine's law** — "zero-dependency arithmetic and statistics" (AGENTS.md); on disk: "ZERO runtime dependencies by law — the system is pure stdlib" (pyproject.toml:14); the engine imports stdlib only (engine.py:72-80). The MCP surface is a consumer-facing integration — the law's scope is the engine, the surface is the question.

- **(a) the optional extra** — `[project.optional-dependencies] mcp = ["ouncemcp"]`: the core stays zero-dep by construction (the dependency never installs unless asked), `pip install kepric-calculate[mcp]` the conventional opt-in, one release train. The conventional shape for optional integrations.
- **(b) the separate distribution** — `kepric-calculate-mcp` depending on the core: maximal isolation; the naming/branding cost + two releases to sync — priced out at a single-maintainer cadence.
- **(c) the hand-rolled zero-dep server** — the protocol is JSON-over-stdio, theoretically stdlib-carriable (json + sys); the maximal-avoidance shape. Cost: the initialize handshake, the schema validation, the version negotiation, the transport framing, the tool listing/dispatch — all hand-carried, and **re-carried at every MCP spec revision**. Also named honestly: the collaborator's stated preference is OunceMCP (Q-mcp-surface question text) — (c) contradicts the preference unless the fetch disappoints.
- **THE SCOPE priced**: the law's scope the engine; the surface may carry a dependency without breaking the law **provided the core distribution never requires it** — (a) guarantees exactly that.

**RECOMMENDED: (a) the optional extra.** Core zero-dep by construction, the conventional shape, one release. (c) held as the honest fallback if OunceMCP's fetched shape disappoints; (b) priced out.

## LEG 4 — the OunceMCP corpus leg (the fetch's shape)

- **The pin**: repo at https://github.com/subbusainath/ouncemcp (the ruling, 2026-11-27; working-note.md:23). **The web leg dark** — FR-MEM-0009 (TAVILY_API_KEY + CONTEXT7_API_KEY absent), named verbatim in the ruling. **The two channels**: the pasted docs at the collaborator's sitting (citation-by-carriage) OR the key cure (then the external fetch re-fires).
- **The corpus will carry when fetched**: the authoring form (how a server declares its tools — the wiring behind Leg 1's grain), the transport registration (Leg 2), the dependency's own shape — package name, install weight, its own dependency tree (feeds Leg 3's extra pin), and the license (the MIT redistribution check — REL-1's line, working-note.md:14).
- **What it cannot carry now**: nothing — the seats' unfetched state. OunceMCP's API/build shape is UNPINNED (Q-mcp-surface: "no seat knows it first-hand"); this pricing is framework-independent by design — the ruling's own words: "the design composes at the research; the implementation rides the fetch."

## The honest limits

This pricing rides seat knowledge of the MCP canon, **not a fetched citation** — unverified-externally while the web leg is dark (FR-MEM-0009); the external verification re-fires at the fetch. The three RECOMMENDED defaults are the research's priced recommendations — **the rulings the collaborator's**, routed through Q-mcp-surface at the convening (working-note.md:25). The OunceMCP corpus may re-pin Leg 2's "later growth" and Leg 3's dependency line; the census (Leg 0) is tree-truth and stands.

*Everything above cites what was read: engine.py (:13-27, :66-67, :72-80, :86-89, :112-131, :134-158, :780-795, :1087-1217, :720, :1008, :1056); working-note.md (:14, :18, :23-25); Q-mcp-surface + ruling (junro, open); the route's mcp stage (junro query status); pyproject.toml (:9, :14). Read-only held — no edits, no store writes; the report rides this return for shinko's packet.*
