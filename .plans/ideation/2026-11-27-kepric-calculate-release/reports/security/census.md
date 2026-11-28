<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — security/census

**Route:** kepric-calculate-release (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-11-28T17:54:05Z |
| 2 | report | tansa | 2026-11-28T17:57:23Z |
## Reported by tansa — 2026-11-28T17:57:23Z

security/census REPORT (tansa, 2026-11-28 — read-only, every claim cited file:line; the map for the stage's other lenses; tree-truth, no re-derivation):

SURFACES (5, one engine underneath all):
S1 CLI kepric-calculate — pyproject.toml:79 → __main__.py:12 → engine.main (engine.py:1221); 30 subcommands, EVERY flag required=True (engine.py:1090-1217); exit codes 0=trace line, 1=named refusal (stderr), 2=argparse tail (engine.py:66-67).
S2 -m forms — python -m kepric_calculate (engine.py:1228-1229); python -m kepric_calculate.mcp (mcp/__main__.py:15-16 → serve.main).
S3 MCP server kepric-calculate-mcp — pyproject.toml:80 → serve.py:199 → server.run() STDIO (serve.py:213); OunceServer("kepric-calculate", discovery="direct") (serve.py:193); 30 tools registered at import (serve.py:195-196), every one effect=Effect.READ (serve.py:185-187).
S4 The wheel — dist/kepric_calculate-0.1.0-py3-none-any.whl + .tar.gz on disk (dist/); ships src/kepric_calculate only: __init__.py, __main__.py, engine.py, py.typed (PEP 561, src/ listing), mcp/{__init__,__main__,catalog,serve}.py (pyproject.toml:102-103); tests NEVER ride the wheel (sdist-only, :111-112); the wheel interior priced on CONFIG — the read instruments' binary blindness — the standing proof the CI's install-the-wheel test (release.yml:66-69).
S5 Supply chain — ouncemcp 1.0.0rc3 pinned with sha256 hashes (uv.lock:842-843, :851-853; deps fastmcp/jsonschema/pydantic/tiktoken :845-850; marker extra=='mcp' NEVER the core, :739); Apache-2.0 (ouncemcp-corpus.md:6); hatchling backend (pyproject.toml:17-18); CI actions checkout@v6 / setup-python@v6 / upload-artifact@v5 / download-artifact@v6 / pypa/gh-action-pypi-publish@release/v1 (release.yml:31,34,41,53,59,85,90) — major-tag pins, NOT SHA-pinned (the named hardening rider).

INPUT CHANNELS (per surface):
C1 argv strings (all required): --a --b pairs (add/subtract/multiply/divide :1091-1094; power :1114-1115; log-beta :1201-1202); single numbers (--a: sqrt :1110, log :1184, exp :1188); --n/--k integers (factorial :1119, combination :1123-1124, log-combination :1196-1197); --part/--whole :1128-1129; --k/--n/--z wilson :1164-1166; --k/--n/--p/--sided binom-test :1170-1173; --x :1176; --q :1180; --n log-factorial :1192.
C2 JSON array strings: --values (sum/count :1106; mean/max/min/median :1133,1147,1151,1155; variance/stddev +--form :1137-1143; quantile +--p :1159-1160; shuffle +--seed :1211-1212); --observed/--expected chisquare :1206-1207.
C3 enum tokens: --form {population,sample} (:1138,:1143), --sided {two,one} (:1173) — argparse carries NO choices=; the doctrine owns them at runtime (catalog.py:63-66), the side-table _ENUMS :67-71.
C4 free text: derive-seed --text ANY string → blake2b, 8 bytes (:1216, :1074); shuffle --seed an integer string (:1212).
C5 MCP tool arguments: client JSON per the walked schemas — every flag type string, required, additionalProperties=false, enums rendered (catalog.py:131-133, :205-210) — then the SAME engine argv path in-process.

CODE-PATH MAP (input → gate → handler; every path ends at _emit/_emit_pair/_emit_list → ONE JSON trace line on stdout, engine.py:113-159):
- numeric flags → _parse_number (strict regexes, inf rejects; :93-103) → _cmd_* → _emit; integers → _require_int (:280-290); enums → _require_enum (:293-303); arrays → _require_array (json.loads, must be list; :226-245) → _require_numeric_array (finite, non-bool, non-empty; :306-329) for the statistical ops; sum/count re-gate in-handler (:248-277).
- DOMAIN refusals per handler (zero divisor :215-222; log's non-positive a; ppf's q outside (0,1); chisquare's length/positivity mismatches; shuffle's non-integer seed) + RANGE refusals (inf results :124-129, :150-156); a refusal = doctrine block on stderr, exit 1, stdout byte-empty (:87-90); the raw input echoes back in both trace (:130-131) and refusal blocks (:166, :234, :287, :300) — output reflection, JSON-escaped, no code path consumes it as code.
- MCP path: tool args → pydantic create_model per record (enum flags Literal, serve.py:64-113) → args.model_dump() → run_op composes the same argv, engine.main in-process, stdout/stderr captured (catalog.py:90-98) → exit 0 → Trace(line=stdout) verbatim (serve.py:171-173); nonzero → InvalidInput(stderr_text) (:174).
- import-time paths: catalog._walk introspects argparse privates (parser._actions/_name_parser_map, catalog.py:169-173); _census refuses drift from 30 (:233-241); serve's enum-table miss refuses doctrine-shaped (:92-101); ouncemcp absent → doctrine block + SystemExit(2) (serve.py:43-50).

TRUST BOUNDARIES (the claim to map; the mechanism lens proves):
- The engine imports ONLY argparse, hashlib, json, math, random, re, statistics, sys, typing (engine.py:72-81) — zero hits for os/subprocess/socket/open( in engine.py (grepped): compute only — parse → arithmetic → print; output touches stdout/stderr alone (:89, :131); the seeded shuffle is random.Random(seed).shuffle in-process (:1056), derive-seed a digest (:1074).
- The MCP server listens on NOTHING: stdio JSON only (serve.py:213); a network surface never opened (the ruling, Q-mcp-surface ruling-2: HTTP priced as later growth, the security stage gating it).
- The ouncemcp seam: untrusted client bytes reach third-party code (ouncemcp + fastmcp/pydantic/tiktoken in-process) — the ONE place input crosses a boundary the engine does not own; two validation layers before the engine (pydantic model → argv gates); OunceMCP redacts handler error messages for URLs/paths (serve.py:18-19, U3) — the doctrine content verified never-redacted (tests/test_mcp.py containment law, :325-326).
- The supply-chain boundary: the core wheel imports zero third-party code (dependencies = [] pyproject.toml:61; the core's import graph never touches mcp/ — hyoka's first-hand grep); ouncemcp is the consumer's opt-in via the extra (uv.lock:739) — the package rides THEIR maturity (pre-1.0 rc, their external security review pending, ouncemcp-corpus.md:6).
- The CI boundary: id-token: write on the publish job ONLY (release.yml:82-83), zero API tokens in the tree (release.yml:7-10), the publish behind build+test-the-wheel green (:74); the un-pinned surface = the actions' major-tags (the SHA hardening rider).

The census complete: 5 surfaces, 5 input channels, every channel → parse gates → 30 handlers → 1 trace line; no network, no filesystem, no environment reads, no eval — the claims named for the mechanism lens to prove.
