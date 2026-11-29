<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — records/path-operand-lane

**Route:** kepric-calculate-release (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-11-29T15:16:34Z |
| 2 | report | jikko | 2026-11-29T15:21:51Z |
## Reported by jikko — 2026-11-29T15:21:51Z

records/path-operand-lane REPORT (jikko, 2026-11-29 — one act, one test placed at tests/test_mcp.py:392-430; the suite 122 passed in 4.72s — 121 + 1, one test both cases inside it; ruff All checks passed!; pyright 0 errors 0 warnings 0 informations; zero ignores): THE LANE: test_call_tool_operand_token_redaction — the two cases ('/etc/passwd' → '<path>'; 'https://example.com' → '<url>') through kepric_add via asyncio.run(mcp_server.call_tool(...)) — per case asserting: isError True; the doctrine's non-redacted parts (REFUSED, the full Expected line, the full Next-action line); THE TOKEN RECEIPT: 'Found: a='<path>'' / 'Found: a='<url>'' — the token standing exactly where the operand stood (the quotes and tail the engine's own bytes), THE RAW OPERAND NOT IN THE MESSAGE (removed by the framework); 'Traceback (most recent call last)' never; the wrapper's chrome under the native shape. The docstring naming the class: framework-owned (OunceMCP's classify → redact() at ouncemcp/core/errors.py, outside our package — the engine's bytes intact underneath, pinned at the engine layer by test_add_refusal_doctrine_bytes); error-lane-only (the success lane never redacted — the smoke's identity tests proving it); the upstream ask on the 1.0 watch (OunceMCP at 1.0.0rc3); the alphanumeric lane's scope standing. THE MECHANISM TRACED (supporting, no tree change): redact() at errors.py:191-217 — _URL running BEFORE _INTERNAL_HOST (example.com never degrading to <host>); _PATH → <path>; the whitespace flatten last; the 300-char clip cross-checked against the two escape tests' pinned trim datums (the position arithmetic matching both). THE CLASS PINNED EMPIRICALLY: both token receipts confirmed at the run — the tokens in the Found line, the raw operands absent, the doctrine carried, no traceback; the alphanumeric lane's test untouched, green in the 122. NOT DONE: no other edits (the module docstring's and the a='abc' test's 'the regression lane the 0.2.0 backlog' mentions standing as history); no engine/serve changes (the redaction framework-owned — nothing to cure in our package; the wire lane the uncovered one, now covered); no store writes.
