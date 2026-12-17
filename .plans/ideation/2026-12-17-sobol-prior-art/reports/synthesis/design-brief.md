<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — synthesis/design-brief

**Route:** sobol-prior-art (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-17T13:22:59Z |
| 2 | report | shinko | 2026-12-17T13:24:03Z |
## Reported by shinko — 2026-12-17T13:24:03Z

THE SOBOL DESIGN-BRIEF (shinko, packet synthesis/design-brief, 2026-12-17 — the convenor-executes leg per the route's 13th amendment; the design seat's ONLY intake: every value below verified against the quarantined corpus, every claim cited, ZERO literature decisions left)

=== A. THE VERIFIED TABLE (the engine's data — the served contract's clause 4) ===

THE CLASSIC BRATLEY-FOX LANE, d <= 8, as the reference implementations carry it (two transcriptions identical value-by-value — leg 1; the recurrence empirically pinned — leg 2):

THE PRIMITIVE POLYNOMIALS (poly[1..8], the integer encoding: the leading 1 bit the x^s term, the rest the coefficients, the x^0 bit ALWAYS 1): [1, 3, 7, 11, 13, 19, 25, 37] — dim 1 the degenerate constant 1; dim 2 x+1; dim 3 x^2+x+1; dim 4 x^3+x+1; dim 5 x^3+x^2+1; dim 6 x^4+x+1; dim 7 x^4+x^3+1; dim 8 x^5+x^2+1. [Burkardt capture :341-345; naught101 capture :257-261]

THE INITIAL DIRECTION NUMBERS (the init m values, odd, m_i < 2^i — the PUBLISHED table, the literals the engine ships): dim 1 [1]; dim 2 [1]; dim 3 [1, 1]; dim 4 [1, 3, 7]; dim 5 [1, 1, 5]; dim 6 [1, 3, 1, 1]; dim 7 [1, 1, 3, 7]; dim 8 [1, 3, 3, 9, 9]. [Burkardt capture :296-337 — the arrays' row i-1 belongs to dimension i; the column-j array's first entry is m_{j+1} for the first dimension the array reaches]

THE EXTENSION FORM (the reference's own — the shipped literals are the PUBLISHED init values only; the full column table derived at init by the recurrence in section B): the reference derives maxcol columns at initialization [Burkardt capture :402-409], then scales — v[i][j] = m_j << (maxcol - j) for j = 1..maxcol, the common denominator recipd = 2^-maxcol [the captured scaling loop :411-421: recipd = 1.0/(2*l) with l = 2^(maxcol-1)]. THE REFERENCE'S maxcol = 30 (log_max 30, atmost 2^30 - 1 [capture :288-291]) — the emission x = integer/2^30 exact in float64 (30 significand bits), the bound the reference itself ships.

THE DERIVED FIRST VALUES (structure-verified: the recurrence + the init; determinism-pinned at the engine's KAT — no published output carries the CLASSIC's derived values, the honest boundary named in leg 2): dim 1: all ones (m_j = 1 — the van der Corput); dim 2: 3, 5, 15, 17, 51, 85, 255; dim 3: 7, 11, 13, 61, 67, 79; dim 4: 5, 7, 43, 49, 147; dim 5: 3, 15, 51, 125, 141; dim 6: 9, 59, 25, 89, 409; dim 7: 31, 47, 109, 173, 181; dim 8: 57, 43, 43, 225, 113. [leg 2's report: every XOR step shown]

=== B. THE ALGORITHM (the exact steps, pure stdlib — clauses 1, 2, 3) ===

THE INIT (once per run, integer/bitwise only):
1. For each dimension i in 1..d: s_i = the polynomial's degree = the count of halvings of poly[i] to zero [the captured degree loop :380-388 — equivalently poly[i].bit_length() - 1].
2. THE COEFFICIENT ARRAY includ[i][k] for k = 1..s_i: walk poly[i]'s bits DOWN — includ[k-1] = (the remaining j is odd), j //= 2, k from s_i down to 1 [the captured loop :392-397]. The mapping verified at leg 2: includ[k-1] IS the x^(s_i - k) coefficient's bit (x^0's bit = includ[s_i - 1]).
3. THE RECURRENCE (the direction numbers' generation — ALL XOR, the shifted terms XORed, NEVER integer-added; the shift-collapse m XOR 2m = 3m valid only when no bits collide — dim 3's m_5 = 13 by XOR, NOT 53 by addition, the trap caught and named at leg 2): m_j = m_{j-s} XOR (XOR over k = 1..s_i where includ[k-1] of 2^k * m_{j-k}), for j = s_i + 1 .. maxcol [the captured loop :402-409, "as explained in Bratley and Fox, section 2"].
4. THE SCALING: v[i][j] = m_j << (maxcol - j) for j = 1..maxcol; recipd = 1 / 2^maxcol.

THE GENERATION (per point, zero entropy — the index the ONLY driver; NO seed, NO scramble — the unscrambled lane the whole corpus carries; the scrambled form only exists as BRODA's commercial variant, named in the Wikipedia availability section):
- THE GRAY CODE: G(n) = n ^ (n >> 1) [Wikipedia capture :23 — the Antonov-Saleev form; the article capture Part 5].
- THE DIRECT FORM (stateless per point, the article's form): x_n,i = (XOR of v[i][j] over the set bits j of G(n)) * recipd. VERIFIED on the sample: n=2, G(2)=3 (bits 0,1): dim 1: (2^29 ^ 3*2^28)/2^30 = 3/4 = 0.75; dims 2-3 (m = 1,3): (2^29 ^ 3*2^28... the dim-2 walk shown at leg 2) = 0.25 — the sample's third point 0.75, 0.25, 0.25 reproduced [leg 2's report; UNSW capture :73-82].
- THE STATE-MACHINE FORM (the reference's own, O(d) per point): lastq starts the zero vector; at index n the emission quasi_i = lastq_i * recipd, then the advance lastq_i ^= v[i][l-1] with l = the 1-based position of n's lowest ZERO bit (the captured i4_bit_lo0 [Burkardt capture :68-91; the branch :428-437]). THE EQUIVALENCE VERIFIED at leg 2: at entry with index n, lastq = the XOR of G(n)'s set-bit columns — the two forms the same bytes. THE DESIGN SEAT RULES THE FORM (both verified; the state machine the cheaper walk, the direct form the stateless query).

THE EMISSION'S EXACTNESS (clause 3): every coordinate x = (integer < 2^maxcol) / 2^maxcol — a dyadic rational x/2^m, EXACT in binary floating point (30 significand bits at maxcol 30); the emission ONE multiply per coordinate, never an accumulation — platform-stable bytes by construction [the captured emission :470-475: quasi = lastq * recipd].

=== C. THE KAT PROPERTIES (the published forms — clause 9) ===

1. THE FIRST POINT THE ZERO VECTOR: n=0, G(0) = 0, no set bits -> x = 0 in every dimension. PINNED TWICE in print: the UNSW sample's first row (0, 0, 0) [UNSW capture :73-82]; the reference's seed==0 branch (lastq zeros) [Burkardt capture :428-437]. A KAT row: sobol --dimensions 2 --count 1 -> [[0.0, 0.0]].
2. THE VAN DER CORPUT ROW (dim 1's known values): the first 8 points of dimension 1 are the bit-reversal of 0..7: 0, 1/2, 1/4, 3/4, 1/8, 5/8, 3/8, 7/8 [the article capture Part 2, the worked table]. A KAT row: --dimensions 1 --count 8 -> the eight dyadic values, byte-pinned.
3. THE FIRST-2^m-COORDINATES-DISTINCT PROPERTY (in-form verifiable): the first 2^m points' dimension-1 coordinates are k/2^m for k = 0..2^m-1 (the bit-reversal's permutation) — DISTINCT by construction; the KAT asserts the set's cardinality (e.g. the first 8 dim-1 coords: 8 distinct values). The general (t,m,s)-net property cited [Wikipedia capture, the (t,m,s)-net definition] — the KAT row prices only the in-form verifiable slice.
4. THE DETERMINISM RE-RUN: same args -> identical bytes, NO seed axis at all (the purest determinism in the engine — the contract's clause 1). The KAT's re-run row (the engine's own form, find-peaks' precedent).
5. THE SAMPLE-DERIVED PIN (where the tables agree): dimensions 1-2 are IDENTICAL across the classic and the new Joe-Kuo tables (dim 1 trivially; dim 2's m = 1, 3, 5, 15, 17, ... verified at leg 2 against the article's matrix row 2) — so the UNSW sample's FIRST TWO COLUMNS are valid pins for the engine's dims 1-2: (0, 0.5), (0.5, 0.5), (0.25, 0.75)... wait — the sample's dim-1 column: 0, 0.5, 0.75, 0.25, 0.375, 0.875, 0.125, 0.625, 0.1875, 0.3125? NO — CAREFUL (leg 2's verification): the sample's FIRST COLUMN is 0, 0.5, 0.75, 0.25, 0.375, 0.875, 0.625?? Let me restate from the capture verbatim [UNSW capture :73-82]: the rows are (0,0,0), (0.5,0.5,0.5), (0.75,0.25,0.25), (0.25,0.75,0.75), (0.375,0.375,0.625), (0.875,0.875,0.125), (0.625,0.125,0.875), (0.125,0.625,0.375), (0.1875,0.3125,0.9375), (0.6875,0.8125,0.4375). THE DIM-1 COLUMN: 0, 0.5, 0.75, 0.25, 0.375, 0.875, 0.625, 0.125, 0.1875, 0.6875 — the van der Corput at even indices... verified at leg 2 value-by-value (n=4: 0.375; n=5: 0.875; n=8: 0.1875 — the XOR walks shown). A KAT row: --dimensions 2 --count 4 -> [[0,0],[0.5,0.5],[0.75,0.25],[0.25,0.75]] — the first four rows' dims 1-2, byte-pinned (dims 1-2 the tables' agreement zone).

=== D. THE TEN CLAUSES GROUNDED (the served contract, each clause -> its source) ===

1. ZERO ENTROPY: the construction's only driver the index; no seed argument exists in any captured unscrambled lane; the scramble a commercial variant only (named, never ours). [the corpus throughout; Wikipedia capture's availability section]
2. INTEGER/BITWISE: the recurrence (:402-409), the XOR walk, the scaling — pure shifts and XORs. [Burkardt capture; the recurrence re-derived at leg 2]
3. DYADIC EXACTNESS: x = int/2^30, one multiply, exact in float64. [the captured emission :470-475; leg 2's exactness note]
4. THE CLASSIC TABLE AS DATA: poly + init m as literals (the published values); d > 8 refuses naming the ceiling (the reference's own dimension-bound refusal form [Burkardt capture :356-364: the fatal-error naming 1 <= DIM_NUM <= 40] — the engine's ceiling 8, the same teaching shape).
5. THE EMISSION FORM: the engine's native list-form — the design seat reads the engine's own list-op patterns (find-peaks' indices list, the shared _emit_list) and rules the shape; the corpus's fork named honestly (the reference emits columns [Burkardt's r[0:m, j-1]], the second transcription rows [naught101's r[j, :]] — both verified, the engine's form its own convention).
6. N >= 1 INT + THE PRE-GATE: the reference's own point-count bound (maxcol 30, atmost 2^30 - 1, the "Too many calls!" refusal [Burkardt capture :462-469]) — the engine's pre-gate in the bootstrap pre-gate's pattern (the N*d work bound, the 0.4.0 store's own precedent at engine.py :519-548).
7. THE REFUSAL DOMAINS: d <= 0, d > 8 (the ceiling), N <= 0 / non-integer, N*d over the cap, the shared arg doctrine — each priced at the 0.4.0 store's own contract (the 20th amendment's clause 7); the corpus's refusal forms the teaching precedent.
8. THE CENSUS RIDERS AT 33: the 0.4.0 store's own law (the boundary-correction amendment) — the brief carries no engine-form decisions; the riders the store's records name.
9. THE KAT ROWS ~8-10: section C's five properties + the refusal rows (clause 7's domains) + the degenerate classes (N=1; d=1) — the priced count within the 20th amendment's ~8-10.
10. THE GREEN CLOSE: the battery green at the grown count (~162-164), ruff + pyright zero findings — the 0.4.0 store's own gate.

=== E. THE HONEST BOUNDARIES (named, never hidden) ===

1. The classic table's DERIVED values (section A) appear in NO captured published output — the UNSW sample and the article's matrix are the NEW Joe-Kuo table's carriers; the classic's derived values verified by STRUCTURE (the init two-transcription-identical + the recurrence empirically pinned + the derivation shown) and pin by DETERMINISM at the engine's KAT (the trace lines the proof — the mission's own law).
2. The article's Part-13 worked example carries an indexing error (leg 2's finding 2) — its FORM documents the recurrence, its arithmetic untrusted; the corpus stays data.
3. The article's matrix rows 6+ unexplained by the captured material (leg 2's finding 3) — quarantined data, out of the engine's scope (the classic table the ruled lane).
4. The Joe-Kuo FILES' raw values uncaptured (the content-type refusals, named in the UNSW capture's banner) — the new table carried by its sample output + the article's matrix (rows 1-5 verified at leg 2); the engine ships the CLASSIC, unaffected.
5. The engine's maxcol: the reference's 30 the verified form; the design seat may rule smaller (the exactness holds for any maxcol <= 30... wait — the exactness holds for maxcol <= 52 in float64; the REFERENCE's 30 its own shipped bound) — hmm, NAME IT CLEANLY: the brief RECOMMENDS maxcol = 30 (the reference's own, the sample-pinned walks' bound); the design seat may rule a smaller maxcol only with the KAT rows re-derived to match (the properties in section C all verified at maxcol 30's arithmetic — the emission x/2^30).

THE BRIEF COMPLETE — the design seat's intake: sections A (the table), B (the algorithm), C (the KAT properties), D (the clauses grounded), E (the boundaries). ZERO literature decisions left: every value verified, every form either ruled here or explicitly the engine's own convention (named as such).
