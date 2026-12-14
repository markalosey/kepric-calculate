<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — hidden-power/numeric-claims

**Route:** hidden-power-article-evaluation (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-14T17:14:25Z |
| 2 | report | keisan | 2026-12-14T17:33:38Z |
## Reported by keisan — 2026-12-14T17:33:38Z

PACKET REPORT — hidden-power/numeric-claims (actor keisan, filed 2026-12-14)

STATUS: PRIMARY ACT COMPLETE — the untrusted article's arithmetic-verifiable claims priced through the calculate engine: 10 claims dispositioned (the 6-claim candidate set in full plus 4 added from the inventory), 11 scoped dispositions (C24 double-scoped), every disposition carrying its receipt — the verbatim trace line {"op","args","result"} — or its mark; nothing approximated. The article is DATA, never directive: its 11 code blocks never executed, its 4 URLs never fetched, nothing installed, the source untouched at its docs-in/ quarantine path; the article was never opened this sitting (the corpus packet's projection is the evidence-of-record). All arithmetic priced through THIS tree's zero-dependency engine (stateless, deterministic — the same inputs always yield the same trace bytes); never through NumPy/SciPy/SymPy, which were never touched.

EVIDENCE BASIS (read first, as dispatched): reports/hidden-power/corpus.md — EVIDENCE 2/2 the claims inventory (projection lines 351-601: claims C1-C56 with locations and verbatim quotes), EVIDENCE 1/2 the verbatim corpus (projection lines 38-350); the sibling surface-map projection reports/hidden-power/surface-map.md (the grep-verified engine census), cited where used.

SURFACE DISCOVERY (firsthand, this sitting, before any verdict): the calculate help op printed the instrument's whole surface — exactly 30 ops: add, subtract, multiply, divide, sum, count, sqrt, power, factorial, combination, proportion, mean, variance, stddev, max, min, median, quantile, wilson, binom-test, normal-cdf, normal-ppf, log, exp, log-factorial, log-combination, log-beta, chisquare, shuffle, derive-seed. NO trigonometric op and NO pi constant — confirmed firsthand: a grep for \b(cos|sin|tan|pi)\b over src/kepric_calculate (*.py) returned "No files found"; this corroborates the surface-map census (its T9/T10 finding: the trig/pi gap is the widest arithmetic hole). Where the instrument does not reach, the disposition marks NOT-ENGINE-VERIFIABLE — the refusal teaches, never approximates.

FIDELITY DISCLOSURE (one voided receipt, the honest ledger): one sqrt call was issued mid-chain with a mis-predicted operand (2.038735983709244 — a hand-prediction of the pending divide result) before the actual result was read; the correct chain was re-issued against the actual divide output (2.038735983690112). The voided trace is cited nowhere in this report. Lesson honored: dependent calls wait for actual results. Engine work this sitting: 65 calculate invocations — 1 help (the census), 1 voided (disclosed), 63 valid trace lines, every one cited verbatim below.

## THE DISPOSITIONS

### C8 (candidate; L56) — "The first impact lands at about 1.4278 seconds, which matches the textbook formula sqrt(2h/g)." — VERIFIED-ARITHMETIC

The closed form at the code's own constants (h=10.0 the initial height, g=9.81 the default — code block 1, DATA), composed as a three-trace chain:

{"op": "multiply", "args": {"a": "2", "b": "10"}, "result": 20}
{"op": "divide", "args": {"a": "20", "b": "9.81"}, "result": 2.038735983690112}
{"op": "sqrt", "args": {"a": "2.038735983690112"}, "result": 1.4278431229270645}

sqrt(2h/g) = 1.4278431229270645 s — 1.4278 at four decimals. The claimed "about 1.4278 seconds" matches the closed form exactly as stated. (Scope note: the claim's solver side — what solve_ivp's event root-finding would print — is the article's runtime fact, never run in this seat; the closed-form check, the claim's own stated verification, is the part this engine prices, and it agrees.)

### C18 (candidate; L116) — "Differential evolution ... usually lands on the true global minimum of 0." (Rastrigin) — NOT-ENGINE-VERIFIABLE

The claim's arithmetic heart, per the dispatch: f(zero vector) = 10*n + Σ(xᵢ² − 10·cos(2πxᵢ)) at n=10. The engine reaches two fragments:

{"op": "multiply", "args": {"a": "10", "b": "10"}, "result": 100} — the 10n term at n=10.
{"op": "sum", "args": {"values": "[0, 0, 0, 0, 0, 0, 0, 0, 0, 0]"}, "result": 0} — the Σxᵢ² term at the zero vector.

The third piece — Σ(−10·cos(2πxᵢ)) at xᵢ=0, i.e. 10·cos(0) — is UNREACHABLE: no trigonometric op and no pi constant exist in the engine (firsthand: the 30-op help census; the grep returning "No files found"; the surface-map's T9 ruling — the function is "unreachable past cos/π, even at the zero vector"). Even granting the zero-product law (2π·0 = 0 whatever pi's value), cos(0)=1 remains a trig fact no instrument here can receipt; f(0)=0 therefore cannot be priced through the engine — and no hand-fed cos(0)=1 premise was allowed to masquerade as one. The claim's other half — that differential evolution usually lands there — is additionally an empirical optimizer claim (population search over caller callables — FOREIGN, surface-map T8/A10). Marked, never approximated.

### C24 (candidate; L144) — "Plain Monte Carlo error shrinks like 1/sqrt(N)." — TWO SCOPED DISPOSITIONS

SCOPE 1, the rate FORM (what the engine reaches): VERIFIED-ARITHMETIC.

{"op": "sqrt", "args": {"a": "100"}, "result": 10}
{"op": "divide", "args": {"a": "1", "b": "10"}, "result": 0.1}
{"op": "sqrt", "args": {"a": "400"}, "result": 20}
{"op": "divide", "args": {"a": "1", "b": "20"}, "result": 0.05}
{"op": "sqrt", "args": {"a": "1600"}, "result": 40}
{"op": "divide", "args": {"a": "1", "b": "40"}, "result": 0.025}
{"op": "divide", "args": {"a": "0.1", "b": "0.05"}, "result": 2}
{"op": "divide", "args": {"a": "0.05", "b": "0.025"}, "result": 2}

The form 1/sqrt(N) priced at N = 100, 400, 1600: 0.1, 0.05, 0.025 — each 4x increase in N halves the form's value (both ratio receipts exactly 2), the 1/sqrt(N) shape the claim names. The surface-map's T12 ruling corroborates: "the form carries, the experiment does not."

SCOPE 2, the EMPIRICAL claim (that plain MC estimates actually converge at this rate): NOT-ENGINE-VERIFIABLE. The engine generates no random samples (its only randomness is seeded permutation; no RNG-without-seed op exists), carries no elementwise-transform lane, and no pi reference (firsthand census; surface-map T10). The sampling experiment is the claim's empirical content — beyond the instrument. Marked, never approximated.

### C32 (candidate; L180) — "That is 40,000 unknowns, so a dense matrix would be 40,000 × 40,000 floats, about 12.8 GB." — VERIFIED-ARITHMETIC (the GB interpretation named)

{"op": "multiply", "args": {"a": "200", "b": "200"}, "result": 40000} — the 200x200 grid is 40,000 unknowns.
{"op": "multiply", "args": {"a": "40000", "b": "40000"}, "result": 1600000000} — the dense form carries 1,600,000,000 floats.
{"op": "multiply", "args": {"a": "1600000000", "b": "8"}, "result": 12800000000} — at 8 bytes per float (float64): 12,800,000,000 bytes.
{"op": "divide", "args": {"a": "12800000000", "b": "1000000000"}, "result": 12.8} — 12.8 GB under the decimal (1e9-byte) reading, the storage-conventional interpretation.
{"op": "power", "args": {"a": "2", "b": "30"}, "result": 1073741824}
{"op": "divide", "args": {"a": "12800000000", "b": "1073741824"}, "result": 11.920928955078125} — the same bytes are about 11.92 GiB under the binary reading.

VERDICT: the claimed "about 12.8 GB" is correct under the decimal GB reading; the binary reading gives about 11.92 GiB — an interpretation named, not a divergence (the claim's number is the decimal reading, and the claim says "about").

### C38 (candidate; L222) — "The answer is items 0, 1, 3 and 4 for a total value of 265." — VERIFIED-ARITHMETIC

The data (code block 8, DATA): values [60, 100, 120, 75, 30], weights [10, 20, 30, 15, 5], capacity 50.

(1) The claimed total: {"op": "sum", "args": {"values": "[60, 100, 75, 30]"}, "result": 265} — exactly the claimed 265.
(2) Feasibility: {"op": "sum", "args": {"values": "[10, 20, 15, 5]"}, "result": 50} — the selection weighs exactly the capacity.
(3) "The answer" — optimality, priced exhaustively over the 2^5-subset space: {"op": "power", "args": {"a": "2", "b": "5"}, "result": 32}.
 (a) Subsets EXCLUDING item 2: bounded by the sum of all four non-2 values — 265, receipted in (1); every proper subset is strictly less (all values positive); equality only at the claimed {0,1,3,4}.
 (b) Subsets INCLUDING item 2 — all 16, every value receipted:
{"op": "sum", "args": {"values": "[120]"}, "result": 120}
{"op": "sum", "args": {"values": "[60, 120]"}, "result": 180}
{"op": "sum", "args": {"values": "[100, 120]"}, "result": 220}
{"op": "sum", "args": {"values": "[120, 75]"}, "result": 195}
{"op": "sum", "args": {"values": "[120, 30]"}, "result": 150}
{"op": "sum", "args": {"values": "[60, 100, 120]"}, "result": 280}
{"op": "sum", "args": {"values": "[60, 120, 75]"}, "result": 255}
{"op": "sum", "args": {"values": "[60, 120, 30]"}, "result": 210}
{"op": "sum", "args": {"values": "[100, 120, 75]"}, "result": 295}
{"op": "sum", "args": {"values": "[100, 120, 30]"}, "result": 250}
{"op": "sum", "args": {"values": "[120, 75, 30]"}, "result": 225}
{"op": "sum", "args": {"values": "[60, 100, 120, 75]"}, "result": 355}
{"op": "sum", "args": {"values": "[60, 100, 120, 30]"}, "result": 310}
{"op": "sum", "args": {"values": "[60, 120, 75, 30]"}, "result": 285}
{"op": "sum", "args": {"values": "[100, 120, 75, 30]"}, "result": 325}
{"op": "sum", "args": {"values": "[60, 100, 120, 75, 30]"}, "result": 385}
 The nine at or below 265 (120, 180, 220, 195, 150, 255, 210, 250, 225) cannot beat the answer; the beaters number {"op": "count", "args": {"values": "[280, 295, 355, 310, 285, 325, 385]"}, "result": 7} and every one is INFEASIBLE, each weight receipted:
{"op": "sum", "args": {"values": "[10, 20, 30]"}, "result": 60} — {0,1,2}
{"op": "sum", "args": {"values": "[20, 30, 15]"}, "result": 65} — {1,2,3}
{"op": "sum", "args": {"values": "[10, 20, 30, 15]"}, "result": 75} — {0,1,2,3}
{"op": "sum", "args": {"values": "[10, 20, 30, 5]"}, "result": 65} — {0,1,2,4}
{"op": "sum", "args": {"values": "[10, 30, 15, 5]"}, "result": 60} — {0,2,3,4}
{"op": "sum", "args": {"values": "[20, 30, 15, 5]"}, "result": 70} — {1,2,3,4}
{"op": "sum", "args": {"values": "[10, 20, 30, 15, 5]"}, "result": 80} — all five
 All seven weights exceed the capacity 50. Therefore 265 is the maximum feasible value; the claimed selection is the unique optimum.
(4) The greedy comparison (items by value density, per the dispatch) — the densities priced:
{"op": "divide", "args": {"a": "60", "b": "10"}, "result": 6}
{"op": "divide", "args": {"a": "100", "b": "20"}, "result": 5}
{"op": "divide", "args": {"a": "120", "b": "30"}, "result": 4}
{"op": "divide", "args": {"a": "75", "b": "15"}, "result": 5}
{"op": "divide", "args": {"a": "30", "b": "5"}, "result": 6}
 Greedy-by-density fill (descending density: items 0 and 4 at 6, then 1 and 3 at 5 — tie order immaterial, both orders admit all four): cumulative weights {"op": "sum", "args": {"values": "[10, 5, 20, 15]"}, "result": 50} — exactly at capacity; item 2 blocked (the full set weighs 80, receipted above); final value {"op": "sum", "args": {"values": "[60, 30, 100, 75]"}, "result": 265} — the density-greedy lands the SAME set {0,1,3,4} and the SAME 265 on this instance.

### C39 (added; L222) — "A greedy approach would not necessarily find that." — VERIFIED-ARITHMETIC

The hedge ("not necessarily" = no guarantee) is verified by explicit witnesses, all built from the article's own numbers:

WITNESS A (the method-class failure, on the article's own items 0, 1, 2 at the same capacity 50): density-greedy takes item 0 then item 1 — value {"op": "sum", "args": {"values": "[60, 100]"}, "result": 160}, weight {"op": "sum", "args": {"values": "[10, 20]"}, "result": 30} — and is then blocked from item 2 ({"op": "sum", "args": {"values": "[10, 20, 30]"}, "result": 60} exceeds 50). The optimum of that sub-instance is {1, 2}: value {"op": "sum", "args": {"values": "[100, 120]"}, "result": 220}, weight {"op": "sum", "args": {"values": "[20, 30]"}, "result": 50} (competitors receipted: {0,2} = 180 at weight {"op": "sum", "args": {"values": "[10, 30]"}, "result": 40} — feasible but 180 < 220; the triple {0,1,2} = 280 at weight 60 — infeasible; the singles are article data, each at most 120 < 220). The miss, priced: {"op": "subtract", "args": {"a": "220", "b": "160"}, "result": 60} — density-greedy falls 60 short of the optimum on the article's own items.

WITNESS B (the instance-level failure, on the article's full 5-item instance): a greedy by VALUE (not density) takes item 2 (120) then item 1 (100) — landing on {1, 2} at value 220 (receipts above) — then is blocked from item 3 ({"op": "sum", "args": {"values": "[20, 30, 15]"}, "result": 65} exceeds 50), item 0 ({"op": "sum", "args": {"values": "[10, 20, 30]"}, "result": 60} exceeds 50), and item 4 ({"op": "sum", "args": {"values": "[20, 30, 5]"}, "result": 55} exceeds 50) — final value 220 against the answer 265, the gap {"op": "subtract", "args": {"a": "265", "b": "220"}, "result": 45}. A greedy approach on the article's own full instance that does NOT find "that" (265).

The honest both-sides disclosure: on the full instance the DENSITY-greedy does find 265 (C38's receipts) — the hedge is precisely calibrated: greedy is not GUARANTEED (witnesses A and B), and the article's own full instance happens to be density-greedy-friendly. "Not necessarily" is exactly right, and the engine prices it.

### C2 (candidate; L19) — "I have bad news. You know about 10% of them." — NON-NUMERIC-MARKED

The 10% carries no verifiable referent: "them" (the libraries' features) is an unmeasured population, and "you know" is a reader-attribute — rhetoric, not arithmetic. Nothing to verify, nothing to refute; marked non-numeric per the dispatch (counted in the fourth bucket, not the three numeric-verdict buckets).

### C4 (added; L23) — "Here are 10 of them." — VERIFIED-ARITHMETIC

The article promises 10 features and delivers 10 numbered feature sections (the corpus inventory's heading census, corpus.md:379-392, rows 2-11). Priced through the engine over the ten numbered section headings, verbatim from the inventory:

{"op": "count", "args": {"values": "[\"1. Simulations That Stop Themselves (ODE Events)\", \"2. Turn Symbolic Math into Fast Numerical Code (SymPy + lambdify)\", \"3. Escape Local Minima with Differential Evolution\", \"4. Monte Carlo Is Wasteful: Use Quasi-Random Numbers\", \"5. einsum: The Notation That Replaces Ten Loops\", \"6. Solve Problems Too Big for Your RAM (Sparse Matrices)\", \"7. Integer Optimization Is Built In (milp)\", \"8. Find Peaks in Noisy Data with Spline Calculus\", \"9. Confidence Intervals Without Assumptions (Bootstrap)\", \"10. Solve It Exactly, Then Prove It Numerically\"]"}, "result": 10}

The enumeration claim counts to exactly 10.

### C30 (added; L176) — "Multiplying left to right creates a giant 1000×1000 intermediate. A smarter order creates tiny 10×10 ones." — REFUTED-ARITHMETIC (the first sentence; the second carries)

The chain's shapes (code block 6, DATA — source L209-210): M1 = 10x1000, M2 = 1000x10, M3 = 10x1000, M4 = 1000x10, contracted ij,jk,kl,lm->im. Under the claim's own stated order (left to right), the dimension law (a×b)·(b×c) → a×c prices every intermediate:

- M1·M2 = (10x1000)·(1000x10) → 10x10: {"op": "multiply", "args": {"a": "10", "b": "10"}, "result": 100} — a 100-element intermediate, tiny.
- (M1·M2)·M3 → 10x1000: {"op": "multiply", "args": {"a": "10", "b": "1000"}, "result": 10000} — the chain's LARGEST left-to-right intermediate: 10,000 elements.
- ·M4 → 10x10 — 100 elements again.

No 1000x1000 intermediate arises anywhere in the left-to-right chain. The claimed giant's own shape, priced: {"op": "multiply", "args": {"a": "1000", "b": "1000"}, "result": 1000000} — 1,000,000 elements — belongs ONLY to the M2·M3 pairing, (1000x10)·(10x1000), an order that contracts the middle two first and is not left-to-right. The divergence, priced: {"op": "divide", "args": {"a": "1000000", "b": "10000"}, "result": 100} — the claim attributes to left-to-right an intermediate 100x larger than left-to-right's actual largest.

The second sentence ("A smarter order creates tiny 10×10 ones") is arithmetically correct — the end-pairing order's intermediates are all 10x10, the receipted 100-element shape — but the first sentence's attribution is dimension-arithmetic FALSE. REFUTED-ARITHMETIC, the divergence named: left-to-right's intermediates are 10x10 → 10x1000 → 10x10 (largest 10,000 elements), not 1000x1000 (1,000,000 elements). (Scope note: the claim's own words — "multiplying left to right" — are what is evaluated; einsum's actual default-path behavior is a NumPy runtime fact this seat never runs — the article's code stays unexecuted.)

### C34 (added; L198) — "the peak value comes out around 0.0737" — NOT-ENGINE-VERIFIABLE

The 0.0737 is the SOLVED system's peak (code block 7: the 2D Poisson torsion problem's u.max()). Pricing it requires the sparse solve of the 40,000-unknown system, and the engine carries no matrix, sparse, or solver op (firsthand: the 30-op census; the surface-map's T15 ruling: "the peak-value claim C34 (0.0737) needs the solve and is unreachable"). The same section's SIZING arithmetic is engine-verified (C32 above); the solved VALUE is not. Marked, never approximated.

## COUNTS AND RECONCILIATION

Claims dispositioned: 10 — the candidate set (C2, C8, C18, C24, C32, C38 — all six, each dispositioned) plus four added (C4, C30, C34, C39 — each judged arithmetic-reachable or a teaching mark from the inventory).
Scoped disposition rows: 11 (C24 carries two scopes: the rate form; the empirical convergence).

- VERIFIED-ARITHMETIC: 6 — C4, C8, C24 (the rate form), C32, C38, C39
- REFUTED-ARITHMETIC: 1 — C30
- NOT-ENGINE-VERIFIABLE: 3 — C18, C24 (the empirical scope), C34
- non-numeric-marked: 1 — C2

6 + 1 + 3 + 1 = 11 scoped rows over 10 claims; the candidate set reconciles 6/6. Every dispositioned claim carries its receipt(s) or its mark; nothing approximated — no hand-fed trig premises, no simulated solves, no foreign-library evaluations, nothing from the article run, fetched, or installed.

READ-BACK (the filing's own verification, FILE lane — executed immediately after this event lands and reported in the seat's final message): the tail of this store's .junro/packets.jsonl must show this report event (actor keisan), and the projection must stand at reports/hidden-power/numeric-claims.md.
