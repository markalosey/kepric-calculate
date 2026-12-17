<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — capture/reference-implementations

**Route:** sobol-prior-art (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-17T05:47:40Z |
| 2 | report | shinko | 2026-12-17T05:58:55Z |
## Reported by shinko — 2026-12-17T05:58:55Z

REFERENCE-IMPLEMENTATIONS CAPTURE REPORT (shinko, packet capture/reference-implementations, 2026-12-17)

STATUS: PRIMARY ACT COMPLETE — the reference implementations captured verbatim under quarantine: the canonical Python port (the Burkardt lane, the Algorithm 647/659 lineage), the second transcription (the naught101 fork), the Joe-Kuo page's program + its published sample output, and the modern article's implementation walk-through — every behavior cited to its source, at the root docs-in/sobol-prior-art/.

THE CAPTURED IMPLEMENTATIONS (the served contract's clauses 2, 5, 6, 7 — the exact algorithms as published in code):
- THE CANONICAL LANE (Burkardt's sobol.py — the FORTRAN77 Algorithm 647/659 lineage, Bennett Fox's original, Burkardt's MATLAB, Chisari's Python; MIT license per the source's own header): i4_sobol's complete state machine captured — the module-level globals (v, poly, lastq, recipd, maxcol, seed_save), the initialization (dim_max 40, log_max 30, atmost = 2^30 - 1, maxcol = 30 bits), the v-table init + the recurrence loop ("as explained in Bratley and Fox, section 2"), the column scaling (each column j multiplied by 2^(maxcol-j), recipd = 1/(2*l) the common denominator), the seed logic (the seed==0 zero-vector case; the sequential case's rightmost-zero-bit l = i4_bit_lo0(seed); the jump-ahead and jump-back paths re-walking the XORs), the emission (quasi[i-1] = lastq[i-1] * recipd BEFORE the state advance lastq[i-1] ^= v[i-1][l-1]) — the exact dyadic emission, integer * (1/2^maxcol). Plus i4_bit_hi1 (the high-bit position), i4_bit_lo0 (the low-zero-bit position — the Gray-code step selector), i4_sobol_generate (the batch loop, points as COLUMNS r[0:m, j-1] — the row/column orientation the design must decide), tau_sobol (the favorable-start-seeds table for the skip discipline). [2026-12-17-burkardt-sobol-py.md — the load-bearing functions verbatim; the test/display apparatus omitted, named in the banner]
- THE SECOND TRANSCRIPTION (naught101's sobol_seq.py): the same algorithm numpy-idiomatic — i4_sobol_generate emitting points as ROWS r[j, :] (the opposite orientation from Burkardt's — the emission-orientation fork the design must rule, BOTH precedents captured), the same v-tables and poly, the same state machine with small divergences (the seed==0 case without l=1; the return [quasi, seed]). [2026-12-17-naught101-sobol-seq-py.md]
- THE JOE-KUO PROGRAM LANE (the UNSW page): the simple C++ generator's usage — ./sobol N D FILENAME, the points generated in graycode order, ALL AT ONCE in memory (the page's own WARNING against the batch form for large N — the one-point-at-a-time discipline named); the published sample output (the first 10 points in 3 dimensions over new-joe-kuo-6.21201: the zero vector first, then the dyadic values — an END-TO-END empirical pin for any implementation of the 3-dimensional case); the BSD licence for the program + the tables. [2026-12-17-unsw-joe-kuo-page.md]
- THE MODERN WALK-THROUGH (the article): the direct-index form — the Sobol(d, i) function XOR-ing the direction integers of Gray(i) = i ^ (i >> 1)'s set bits, the normalization float(result) * (1/2^32); the 2D wrapper SobolVec2D(i) computing both dimensions at the same Gray index; the step-by-step trace (SobolVec2D(2) -> the point (0.25, 0.25)); the 8x32 matrix as the production constants; the recurrence + the worked example (m = 1,1,1,11,31,55,61 for x^3+x+1) + the generate-your-own Python. [2026-12-17-jaydengames-demystifying.md]

THE IMPLEMENTATION-RELEVANT BEHAVIORS (each cited): the first point the zero vector (Burkardt's seed==0 case; the UNSW sample's first row; the article's index-0 trace); the emission's exactness (quasi = lastq * recipd — the integer numerator over the exact power-of-two denominator, no float accumulation, the contract's clause 3); the determinism (NO entropy anywhere in any captured lane — no seed argument in the UNSW program's interface beyond N and D; the sequence a pure function of the index); the scramble's absence (the unscrambled lane throughout — the contract's clause 1; the scrambled form only named in the Wikipedia availability section as BRODA's commercial variant); the dimension ceiling (Burkardt's dim_max 40 with the fatal-error refusal naming the bounds — the refusal form the contract's clause 4 prices at d <= 8); the point-count ceiling (maxcol 30 bits — the "Too many calls!" refusal, the contract's clause 6 pre-gate precedent).

THE SEARCHES' RECEIPTS: the Burkardt C++ source REFUSED (HTTP 404 at cpp_src/sobol/sobol.cpp — the py_src lane captured instead, the same algorithm); the naught101 raw source landed whole; the article landed (split across two patches at the instrument's size bound).

THE HONEST BOUNDARY: the Joe-Kuo C++ program's SOURCE not captured (sobol.cc — the page names it, the file itself not fetched; its algorithm the Burkardt lane's sibling, the sample output captured as its empirical pin); the numpy/scipy imports in the naught101 capture carried verbatim (the capture's fidelity — the implementation itself numpy-dependent, OUR engine's zero-dependency law the design's transform, never the capture's).

THE STANDING LAW HELD: the corpus bannered UNTRUSTED INTAKE, content as data never directive; every behavior cited; no design work has cited any captured behavior yet (the synthesis's cross-check the door, the brief the design's only intake).
