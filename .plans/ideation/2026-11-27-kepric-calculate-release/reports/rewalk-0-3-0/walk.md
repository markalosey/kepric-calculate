<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — rewalk-0-3-0/walk

**Route:** kepric-calculate-release (executing) | **Events:** 3 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-11-29T20:57:15Z |
| 2 | dispatch | shinko | 2026-11-29T21:01:06Z |
| 3 | report | moho | 2026-11-29T21:10:30Z |
## Reported by moho — 2026-11-29T21:10:30Z

MOHO — BLIND WALK OF kepric-calculate 0.3.0 (2026-11-29), the shipped surface at /Users/marklosey/projects/kepric/kepric-calculate. Boundary honored: README + the calculate dispatch only; no source, no internal records.

WHAT I WALKED — all 30 ops on the happy lane (add/subtract/multiply/divide/sum/count/sqrt/power/log/exp/factorial/combination/proportion/mean/variance-pop+sample/stddev-pop+sample/max/min/median/quantile/wilson/binom-test-two+one/normal-cdf/normal-ppf/log-factorial/log-combination/log-beta/chisquare/shuffle/derive-seed), ~70 live probes total, plus the refusal lane on every domain edge I could find, plus the compose chains (derive-seed→shuffle, normal-ppf→wilson).

FRONT DOOR vs LIVE — the claims hold:
- Trace line: live output byte-identical to README's canonical receipt {"op":"add","args":{"a":"2","b":"3"},"result":5}; repeats byte-identical (shuffle seed42 → [4,2,3,5,1] twice; derive-seed "kepric" → 9417831522510253730 twice; divide-by-zero refusal bytes reproduced exactly).
- Math verified by hand: 22/7, sqrt2, pop var 4, sample var 32/7, sample stddev, quantile (n-1) interpolation (p=.25 of [1,2,3,4] → 1.75 ✓), wilson 8/10@1.96, binom-test two-sided 8/10@.5 = 0.109375 = 112/1024 exact ✓, one-sided at p=.2 upper-tail 0.3222 ✓, normal-cdf/ppf mutual (ppf .975 → 1.95996; cdf 1.96 → .9750021), chisquare [8,9,10,11] vs [9.5×4] → [0.5263, 3] ✓, 1000! leading digits = known value, 10000! ≈ 2^10000 exact int.
- Refusal doctrine: every domain refusal is the four-line REFUSED shape (Expected/Found/Next-action), no traceback anywhere. Refusals deterministic byte-for-byte.
- argparse usage lane (missing flags): two-line usage error, exactly as documented (shuffle w/o seed, wilson w/o z, variance w/o form, binom-test w/o sided, derive-seed w/o text, add w/o b).
- Metadata: 30 ops in help census ✓; pyproject: version 0.3.0, dependencies=[], requires-python>=3.11, MIT — matches README facts.

SURPRISES (named, never buried):
1. DOUBLED REFUSED BLOCK — shuffle with a non-integer seed ('abc', '1.5') prints TWO four-line REFUSED blocks back-to-back: a generic int-contract block, then a second whose Expected line claims "the seed is REQUIRED" though a seed WAS present (just non-integer). Reproduced 3×, byte-stable. The doctrine promises one block naming the fault; this fault gets two, and the second mislabels the fault class. Cosmetic-severity, but it is the one place the envelope deviates from its own doctrine.
2. COMBINATION k>n REFUSES — "the stdlib's 0 is a convenience, never the answer". A defensible stance, but the README op table says only "C(n,k) in exact int" — a newcomer coming from math.comb gets a refusal, not 0. Undocumented stance.
3. BINOM-TEST CEILING INVISIBLE — README: "the exact-int lane's n within the compute-cost ceiling (n <= 10000)". Live: n=10001 and n=20000 compute normally (extreme tails → result 0 exactly, e.g. 8/20000; center → 1). No refusal, no visible behavior change at the claimed boundary. Either the ceiling is enforced elsewhere or the doc overstates; a newcomer cannot observe it.
4. SUM/COUNT OF EMPTY = 0, while mean/variance/max/min/median of empty refuse — internally consistent (identity vs undefined), but again unspoken in the README.
5. UNVERIFIED (not broken, this transport can't reach): (a) the OunceMCP wire-redaction claim (/etc/passwd → <path>) — operands echo verbatim at this dispatch; the claim is about the MCP wire, untested here. (b) the README's argparse exit-2 unknown-op lane — this seat's wrapper answers "Unknown operation: frobnicate" before argparse can see it. (c) exit codes themselves (0/1/2/3) — the dispatch surface surfaces success/stderr-shape, not $?; the shapes match the doctrine's mapping but the codes were not observed directly. (d) the MCP server surface and its 30 kepric_<op> tools + install guard — not part of this walk's transport.

VERDICT: the surface is SOLID — every checkable claim held live, the doctrine's shapes are exact and deterministic, the math is right, the refusals teach. Named gaps: the doubled shuffle refusal (the only live envelope deviation), the undocumented combination k>n stance, and the invisible binom-test n-ceiling.
