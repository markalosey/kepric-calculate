<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — port/reverify

**Route:** kepric-calculate-release (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-11-28T16:22:24Z |
| 2 | report | kensho | 2026-11-28T16:25:05Z |
## Reported by kensho — 2026-11-28T16:25:05Z

port/reverify REPORT (kensho, 2026-11-27 — the byte-parity re-certification, amendment #74's chain step 4; read-only held, instruments fired, nothing written): (1) THE FULL BYTE-PARITY — PASS: both files read to their ends, two passes each (pass 1 :1-:1191 at the 50KB output cap; pass 2 :1192-:1229 — the cap fell between lines, no line truncated; no line near the 2,000-char cap); PORT 1,229 lines, VIEW 1,229 lines; the comparison depth EVERY LINE OF BOTH BODIES compared line-by-line under identical numbering (the docstring, the imports, all 30 op bodies, the parser, main); THE DIVERGENCE COUNT 0; the packet's warned insertion shift ABSENT — closed by the re-port (both files carry from typing import cast at :81, the two trees numbering identically throughout). (2) THE STRUCTURAL CORROBORATION — PASS: grep ^def |^    return _emit — 74 matches EACH at identical line-number sets (the first :87 def _refuse, the last :1221 def main; e.g. :191 return _emit("add"...), :684, :1057 return _emit_list("shuffle"...) in both); zero shift at any anchor. (3) THE BOUNDARY CHECKS — PASS: :1 #!/usr/bin/env python3 both; :1229 sys.exit(main()) the last line of both; :81 from typing import cast both; :245 return cast(list[object], parsed) both — exact parity. (4) THE RUNTIME CORROBORATION — PASS: one live op through the wrapper (add a=2 b=2) → verbatim {"op": "add", "args": {"a": "2", "b": "2"}, "result": 4} — the ruled shape (op/args/result, raw flags as sent, integral result, timestamp-free). (5) THE STANDING BARS RE-FIRED — PASS: the typecheck receipt verbatim uv run pyright → 0 ERRORS, 0 WARNINGS, 0 INFORMATIONS (the cure's 0/0/0 over the include set — the receipt carried); lint All checks passed (clean over its reach). CERTIFICATION: THE PORT-PARITY HOLDS — RE-CERTIFIED; the divergence count 0; the cure's two lines landed identically in both trees; runtime green; both standing bars green.
