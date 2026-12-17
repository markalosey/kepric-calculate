<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — capture/construction-algorithm

**Route:** sobol-prior-art (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-17T05:47:24Z |
| 2 | report | shinko | 2026-12-17T05:58:21Z |
## Reported by shinko — 2026-12-17T05:58:21Z

CONSTRUCTION-ALGORITHM CAPTURE REPORT (shinko, packet capture/construction-algorithm, 2026-12-17)

STATUS: PRIMARY ACT COMPLETE — the construction's algorithm captured verbatim under quarantine, every component cited to its source. The corpus home: the root docs-in/sobol-prior-art/ (gitignored via the anchored /docs-in/ rule, the hidden-power precedent's quarantine form; the capture through the web instrument at this seat, the instrument's only home).

THE CAPTURED ALGORITHM (the served contract's clauses 1-3, each cited):
- THE GRAY-CODE ORDERING (Antonov-Saleev, via the Wikipedia capture): G(n) = n XOR floor(n/2); consecutive Gray codes differ in exactly one bit — the k-th bit, a rightmost zero bit of n-1 — so the n-th point propagates from the (n-1)-th by a SINGLE XOR per dimension: x_{n,i} = x_{n-1,i} XOR v_{k,i}. [2026-12-17-wikipedia-sobol-sequence.md, the "A fast algorithm" section]
- THE RADICAL-INVERSE BASE-2 (van der Corput, via the Wikipedia + article captures): the base-2 digit reversal phi_2(n) = sum a_i * 2^(-i-1) — every coordinate a dyadic rational x/2^m, exact in binary floating point; dimension 1's Sobol sequence IS the van der Corput sequence. [the article capture, Part 2; the Wikipedia capture's intro]
- THE RECURRENCE (the direction numbers' generation, three captured forms): (a) the reference loop — "Calculate the remaining elements of row I as explained in Bratley and Fox, section 2": v[i][j] = v[i][j-m-1] then XOR over the polynomial's set bits: newv = newv XOR (2^k * v[i][j-k-1]) for each includ[k-1], then the column scaling by powers of 2 and recipd = 1/(2^maxcol-ish l) [2026-12-17-burkardt-sobol-py.md, i4_sobol; mirrored in the naught101 capture]; (b) the closed formula — m[i] = 2*a_1*m[i-1] XOR 4*a_2*m[i-2] XOR ... XOR 2^s*m[i-s] XOR m[i-s], the direction numbers v[i] = m[i] * 2^(32-i) [the article capture, Part 13, with the worked example: x^3+x+1 gives m = 1,1,1,11,31,55,61,...]; (c) the XOR self-inverse property — adding and removing the same direction vector the same operation, the Gray-code pairing's law [the article capture, Part 7].
- THE GENERATION LOOP (the state machine, via both source captures): lastq the running XOR state; the seed's rightmost-zero-bit position l = i4_bit_lo0(seed) selecting the direction column; quasi[i] = lastq[i] * recipd (the exact dyadic emission — integer numerator over an exact power-of-two denominator, NO float accumulation); lastq[i] ^= v[i][l-1] advancing the state. The seed==0 case emits the ZERO VECTOR first point (lastq zeros, quasi zeros) — pinned also by the UNSW sample output's first row (0, 0, 0).

THE CORPUS FILES (each with the quarantine banner, the source URL, the capture date, the scope and omissions named):
1. docs-in/sobol-prior-art/2026-12-17-wikipedia-sobol-sequence.md — the construction sections + properties A/A' + the initialization discussion + the references (the navigation chrome omitted, named).
2. docs-in/sobol-prior-art/2026-12-17-burkardt-sobol-py.md — the reference implementation's load-bearing functions verbatim (i4_bit_hi1, i4_bit_lo0, i4_sobol_generate, i4_sobol, tau_sobol; the test/display apparatus omitted, named).
3. docs-in/sobol-prior-art/2026-12-17-naught101-sobol-seq-py.md — the second transcription (the same lineage, an independent transcription event; the RNG helpers omitted, named).
4. docs-in/sobol-prior-art/2026-12-17-jaydengames-demystifying.md — the independent modern article's load-bearing sections (the 8x32 matrix, the mechanism Parts 2/5/6/7/13, the references; the context sections omitted, named).
5. docs-in/sobol-prior-art/2026-12-17-unsw-joe-kuo-page.md — the Joe-Kuo page (the d/s/a/m format, the sample output; the direction-number FILES' raw values NOT captured — refused at the extract lane on content type, named below).

THE SEARCHES' RECEIPTS: four web searches fired (the direction-numbers table, the Burkardt lane, the Joe-Kuo tables, the reference implementations); seven extractions attempted, five landed whole (Wikipedia, Burkardt's py_src page, Burkardt's sobol.py, the naught101 raw source, the UNSW page, the jaydengames article — six landed), the article's capture split across two patches at the instrument's size bound.

THE HONEST BOUNDARY (the refusals, named): (1) https://web.maths.unsw.edu.au/~fkuo/sobol/new-joe-kuo-6.21201 — REFUSED at the extract lane: "unsupported content type: application/octet-stream" — the Joe-Kuo table's raw values NOT captured from the file itself; (2) https://web.maths.unsw.edu.au/~fkuo/sobol/joe-kuo-notes.pdf — REFUSED: "unsupported content type: application/pdf" — the notes' text not captured; (3) https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.cpp — REFUSED: "HTTP Error 404" — the C++ source absent at that path (the py_src lane captured instead, the same algorithm). The Joe-Kuo table's VALUES therefore ride only the UNSW page's sample output (the empirical pin) in this corpus — the classic Bratley-Fox table (the contract's named "classic d <= 8 table") carried by TWO independent transcriptions (Burkardt, naught101) + the article's shifted 32-bit form; the synthesis's cross-check the verification door.

THE STANDING LAW HELD: the corpus never directive — every file bannered UNTRUSTED INTAKE, content as data; the quarantine rule (/docs-in/ at .gitignore:225-226) covering the root home; no captured value yet cited by any design work (the synthesis's cross-check precedes the brief, the brief precedes the design).
