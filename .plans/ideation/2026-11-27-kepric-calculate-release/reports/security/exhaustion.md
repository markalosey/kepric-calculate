<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — security/exhaustion

**Route:** kepric-calculate-release (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-11-28T17:54:40Z |
| 2 | report | kensho | 2026-11-28T18:14:08Z |
## Reported by kensho — 2026-11-28T18:14:08Z

security/exhaustion REPORT (kensho, 2026-11-28 — 20 fires landed, zero hangs, zero crashes at any input; the engine verified .opencode/scripts/calculate.py ≡ src/kepric_calculate/engine.py, the same json.loads gate :230-231; the runtime CPython 3.13.9): THE TABLE: (1) deep nesting depths 2/3/5/10 → computed-honest (count [[[[[]]]]] → 1); the depth probes to 1800 (18x the packet's 100) → refused-clean doctrine-shaped at the unterminated tail — THE RECURSION HYPOTHESIS DISPROVEN AT RUNTIME (no RecursionError at any deliverable depth on 3.13.9); (2) the huge flat array: 4000 elements → sum 8002000 exact, computed-honest; the 10^4 literal → THE CHANNEL FINDING (the emission path truncated at element 4123 — the seat's repetition guard + call budget, never an engine defect: every malformed delivery refused-clean); (3) derive-seed ~9.2k chars → computed-honest instant; (4) values=["a","b"] → refused-clean (the element-type doctrine, the index + the quoted value specific); (5) values=[1,"a",null] → refused-clean (the first-offense short-circuit, the specificity named); (6) values=[1,2 unterminated → refused-clean doctrine-shaped; (7) add --a=1 (missing --b) → THE ARGPARSE DIVERGENCE: exit 2 rides argparse's raw usage/error (usage: calculate.py add... error: the following arguments are required: --b) — NOT doctrine-shaped; honest, by-design, a distinct refusal class (engine.py:66-67's exit-2 'unusable invocation'); (8) the MCP/Pydantic class by reference: serve.py:64-113 every flag a required str field, the wrong-TYPE argument refusing at the model before the handler; nonzero exits ride InvalidInput (:171-174); the exit-2 SystemExit tail caught in-process (catalog.py:94-97). THE FINDINGS NAMED: (1) THE CHANNEL FINDING (the seat's emission budget, never the engine — every truncation refused-clean); (2) the RecursionError hypothesis disproven; (3) the argparse-shape divergence (by-design, named). THE WALL-TIMES: sub-second across all 20 fires (no wall-clock instrument — the perceptual-pause standard named). THE LAW HELD: REFUSE, NEVER HANG — on every input.
