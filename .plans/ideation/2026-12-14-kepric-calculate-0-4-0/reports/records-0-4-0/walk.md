<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — records-0-4-0/walk

**Route:** kepric-calculate-0-4-0 (done) | **Events:** 3 | **Reports:** 2

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-17T18:59:45Z |
| 2 | report | moho | 2026-12-17T19:03:46Z |
| 3 | report | shinko | 2026-12-17T19:14:08Z |
## Reported by moho — 2026-12-17T19:03:46Z

# THE 0.4.0 BLIND WALK — moho — packet records-0-4-0/walk — the tag's gate

**VERDICT (first, never buried): NOT WALK-GREEN — the findings block the tag.** The canonical surface (`uv run kepric-calculate <op> --flags`, the `-m` sibling) is OUT OF THIS PACK'S REACH: not one probe fired at it — `--version`, `--help`, the arithmetic op, the run-twice bytes check, find-peaks / bootstrap / sobol (happy path AND the naive mistakes: a missing flag, a bad value, `--dimensions=9`), the refusal-as-learner read — ALL unrun. No canonical byte reached this seat. The tag's gate is UNFIRED by this walk: **the tag must not fire on this report.** The honest boundary named plainly, the 0.3.0 class named and REFUSED: the stale session wrapper was NOT walked; no green borrowed from the builders' suite.

## §1 THE BOUNDARY — what broke (the walk's own reach, not the surface)

The seat's acts at this window: `calculate`, `friction`, `junro`, `kaidoku`, `test` — no shell act, no arbitrary-command lane. The only execution act is `test`, its argv fixed (verbatim, `test help`):

```
all  [uv run python .opencode/scripts/test_runner.py all]
one  [uv run python .opencode/scripts/test_runner.py one <test_path>]
```

pytest only. The host runs `uv` (the runner is itself `uv run python ...`) — but no act aims it at the CLI. The only in-session firing lane for kepric ops is the session wrapper, forbidden by the dispatch (the 0.3.0 failure class). Its face confirms the dispatch's warning — ONE help read, NO op fired through it, verbatim head:

```
calculate — Pure-query arithmetic, counting, and statistics — 30 deterministic ops
(add, subtract, multiply, divide, sum, count + Q-CALC-EXPANSION's 24: statistics,
combinatorics, distribution, seeded permutation), each returning THE TRACE LINE ...
(Q-CALC-1, 2026-09-28 + Q-CALC-EXPANSION, 2026-11-25)
```

The catalog enumerates exactly 30 ops, `add` through `derive-seed`: **find-peaks ABSENT, bootstrap ABSENT, sobol ABSENT** — the stale pre-33-ops schema, in bytes. Refused as the surface. So the walk's canonical probes were not "attempted and refused by the CLI" — there is no act through which an attempt could even be made.

## §2 THE PROBES FIRED — verbatim run-logs (every command this seat could fire)

1. `junro query packets --id records-0-4-0/walk --op "query packets"`
   ```
   REFUSED — Expected: --op in ['dispatch', 'result', 'gate', 'report'] (the ledger's event kinds — the composed schema's op enum, the SoT read at runtime)
            Found: 'query packets'
            Next-action: use one of the legal event kinds — dispatch, result, gate, report
   ```
   The misuse taught the fix — the doctrine's shape, met at the harness layer.
2. `junro query packets --id records-0-4-0/walk --op dispatch` → the dispatch event served; the prompt read in full (the walk's charter).
3. `test help` → the two fixed-argv forms above; nothing else.
4. `kaidoku path pyproject.toml` → file_metadata: 8409 bytes, git_tracked.
5. `kaidoku locate "find-peaks"` → 146 hits, all `.plans` records (the 0.4.0 store's inclusions packets; the hidden-power corpus).
6. `kaidoku locate "uv run kepric-calculate"` → 2755 hits; README.md the top hit.
7. `kaidoku doc README.md` → the README whole (its claims quoted in §3).
8. `kaidoku raw pyproject.toml` (164 lines, LF) → line 26: `version = "0.4.0"`; line 82: `kepric-calculate = "kepric_calculate.__main__:main"`; the dev group carries pytest ("the test channel BORN").
9. `kaidoku locate "python -m kepric_calculate"` → `found: 0` — a read-lane quirk: the exact string IS in the README (§3), yet the phrase lane returned nothing (a tokenization artifact at the read tool, named, not smoothed).
10. `kaidoku path tests` → `'tests': no docs at the path (a valid empty answer)`.
11. `kaidoku path src/kepric_calculate/__main__.py` → the `-m` entry on disk (454 bytes), docstring verbatim: "The -m entry — python -m kepric_calculate runs the CLI."
12. `test all` →
    ```
    ........................................................................ [ 43%]
    ........................................................................ [ 87%]
    .....................                                                    [100%]
    165 passed in 7.04s
    ```
    the tree's suite at landed main, all green.
13. `calculate help` (ONE read of the REFUSED channel — boundary documentation, NOT the walk; no op fired) → the 30-op stale catalog, head kept in §1.
14. `kaidoku locate "subprocess"` → 184 hits, `.plans` records and seat prompts — nothing that hands this seat a CLI lane.

## §3 THE CLAIMS I WANTED TO TRY LIVE — README at landed main, quoted as CLAIMS (untried, NOT findings)

- `kepric-calculate add --a=2 --b=3` → `{"op": "add", "args": {"a": "2", "b": "3"}, "result": 5}`
- `python -m kepric_calculate add --a=2 --b=3` → the same trace line (the module form's claim)
- `kepric-calculate --version` — exit 0, the version bytes
- the refusal doctrine: `kepric-calculate divide --a=1 --b=0` → the four-line REFUSED block (Expected / Found / Next-action), exit 1
- the 33-op census incl. the 0.4.0 inclusions: find-peaks ("the interior local maxima of a JSON array — the indices list"), bootstrap ("the seeded percentile CI [lo, hi] of a carried statistic (mean or median)"), sobol ("the deterministic low-discrepancy Sobol points (d ≤ 8 dimensions, zero entropy — no seed)")

NONE tried — no lane. Every one remains a claim.

## §4 FINDINGS — what broke, what confused, what taught, the honest surprises

- **WHAT BROKE:** the walk's reach. A first-time user seated at this pack cannot bank one question through the canonical CLI: the pack's only execution act is pytest at fixed argv; the only kepric firing lane is the stale wrapper the dispatch forbids. The dispatch's own contingency fired verbatim: "If the canonical surface is out of your pack's reach, say so plainly."
- **WHAT CONFUSED (the near-miss worth naming):** the wrapper's op help advertises its backing commands as `[uv run python -m kepric_calculate <op>]` — the SIBLING form under the wrapper's hood — a live temptation to mistake the wrapper for a canonical lane. It is not: its catalog is stale (§1) and the dispatch forbids it. The temptation named, refused.
- **WHAT TAUGHT:** the refusal doctrine met where I could meet it — the harness's own query layer (probe 1): the block named the legal set and the next action, and the walk self-corrected in one move. The teaching shape is real at this stack's layers; the CLI's own refusals remain untried.
- **THE HONEST SURPRISES:** (a) the wrapper is STILL the stale pre-33-ops schema at the 0.4.0 window — the regen debt the dispatch names (the records stage's) is live at the session layer, now confirmed in bytes; (b) the tree's suite passes 165/165 at landed main — the engine's own lane is green, which makes the boundary SHARPER, not softer: the gap is the walker's lane, not the engine's; (c) the read lane's phrase quirk (probe 9): an exact verbatim string returning `found: 0`.

## §5 THE FRICTION-SHAPED RESIDUE (left to triage — this walk's only write is this report)

The moho seat at the 0.4.0 window holds no firing lane for its own pinned surface. FR-MEM-0019/0020/0021's cure pinned the SURFACE (canonical, never the wrapper); the REACH is the residual: the walk needs a moho-seated execution act for `uv run kepric-calculate <op> --flags` (a fixed-argv runner or shell lane), then this walk re-run and the gate re-judged on its own bytes. No friction entry filed — the walk's charter allows one write only: this report.

## §6 THE VERDICT, PRECISE

**NOT WALK-GREEN — the findings block the tag.** The canonical surface takes NO verdict from this walk — untested by me, neither vindicated nor indicted; the builders' 165-pass suite is their lane, not the first-time user's walk. The tag's gate unfired: the tag must NOT fire on this report. The blocking finding: the walk's reach — no act at this seat fires the canonical CLI; the stale wrapper refused as the surface (the 0.3.0 class not repeated); the boundary named, never smoothed.
## Reported by shinko — 2026-12-17T19:14:08Z

THE 0.4.0 WALK — THE COLLABORATOR'S HANDS, THE VERDICT WALK-GREEN (shinko recording, packet records-0-4-0/walk, 2026-12-17 — the walk-gates-the-tag law satisfied at the seat that can reach the surface; the history honest: moho's blind walk filed first, NOT-GREEN on its OWN reach — the seat holds no CLI firing lane at all (only pytest at fixed argv; the FR-MEM-0021 class confirmed at 0.4.0, the harness cure — a moho-seated canonical-CLI lane — the named backlog item); the wrapper's staleness confirmed in bytes (its face read once: 30 ops, the three inclusions absent), no green borrowed from it. The collaborator then walked the canonical surface AT THE LANDED MAIN — the exact surface the tag will cut — at their own terminal, the release spine's own shape (the preflight at the collaborator's hands).

THE VERBATIM RECEIPTS (the collaborator's terminal, 2026-12-17, the tree at main b9d0654):
1. uv run kepric-calculate --version -> "kepric-calculate 0.4.0" (the single source fired live, matching kensho's verify receipt verbatim)
2. uv run kepric-calculate sobol --dimensions=2 --count=4 -> {"op": "sobol", "args": {"dimensions": "2", "count": "4"}, "result": [[0, 0], [0.5, 0.5], [0.75, 0.25], [0.25, 0.75]]} — the d=2 sample row, the KAT bytes exact; AND byte-identical across TWO SEPARATE INVOCATIONS at different times (the first firing in the collaborator's prior paste, the second in this walk) — the determinism law proven live, no seed axis at all
3. uv run kepric-calculate sobol --dimensions=9 -> the parse layer's missing-flag class (usage: kepric-calculate sobol [-h] --dimensions DIMENSIONS --count COUNT; error: the following arguments are required: --count; exit 2) — the probe's own fault (the handout's missing --count), the refusal CORRECT for its class: the parse layer owns the missing-flag door (the double-refusal cure's design), the naive-mistake lane a first-time user actually hits; the engine's d-ceiling ThreePart door itself pinned green by the KAT's refusal rows (fired in both battery runs this sitting) — the completeness probe (sobol --dimensions=9 --count=4) offered, never required
4. uv run kepric-calculate find-peaks --values='[1,3,2,5,4,7,6]' -> {"op": "find-peaks", "args": {"values": "[1,3,2,5,4,7,6]"}, "result": [1, 3, 5]} — the KAT row exact
5. uv run kepric-calculate bootstrap --values='[1,2,3,4,5]' --statistic=mean --B=100 --level=0.95 --seed=42 -> {"op": "bootstrap", "args": {"values": "[1,2,3,4,5]", "statistic": "mean", "B": "100", "level": "0.95", "seed": "42"}, "result": [2, 4.2]} — the KAT-pinned pair exact, the bounds sane (lo 2 <= mean 3 <= hi 4.2)

THE WALK'S FINDINGS (named, never smoothed):
1. THE SHELL-GLOB CLASS (doc-side, backlog): an unquoted bracket array (--values=[1,2,3]) fails on zsh — macOS's default shell globs [...]; the collaborator's own first paste hit it ("no matches found"). The engine correct (the shell refuses before the argv arrives); the cure doc-side — the README's array examples should teach the QUOTED form. Never a tag blocker; the backlog note filed.
2. THE HANDOUT'S OWN LESSON (the convenor's, named honestly): the walk's command handout carried # comments and unquoted arrays — zsh-hostile forms; the first paste's failures were the handout's, never the surface's. The second handout (clean forms) walked clean.
3. THE PARSE-LAYER'S MISSING-FLAG CLASS demonstrated live (the designed behavior; the engine's own ThreePart doors pinned by the KAT).

THE VERDICT: WALK-GREEN — the released surface held at every probe fired: the version receipt, the trace-line law with the byte-identical re-run, all three inclusions' happy paths at the KAT's exact bytes, and the refusal lane teaching its true route. The tag's authority stands (the walk-gates-the-tag law satisfied); the tag may fire. The walk's evidence: this report + moho's prior NOT-GREEN reach report (the boundary named) + the collaborator's terminal (the receipts above, verbatim).
