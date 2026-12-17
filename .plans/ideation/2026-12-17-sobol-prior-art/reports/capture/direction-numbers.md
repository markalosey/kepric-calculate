<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — capture/direction-numbers

**Route:** sobol-prior-art (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-17T05:47:33Z |
| 2 | report | shinko | 2026-12-17T05:58:35Z |
## Reported by shinko — 2026-12-17T05:58:35Z

DIRECTION-NUMBERS CAPTURE REPORT (shinko, packet capture/direction-numbers, 2026-12-17)

STATUS: PRIMARY ACT COMPLETE — the classic d <= 8 direction numbers captured verbatim from TWO independent transcriptions (the composition's two-source requirement met at the capture), plus a third independent carrier in a different form (the shifted 32-bit production matrix), every value cited to its source, under quarantine at the root docs-in/sobol-prior-art/.

THE CAPTURED TABLE — the classic Bratley-Fox values (the contract's clause 4, "the classic d <= 8 table"), as the reference implementations carry them:
- THE PRIMITIVE POLYNOMIALS (poly[0:8], dimensions 1-8): [1, 3, 7, 11, 13, 19, 25, 37] — dimension 1 the degenerate constant 1; dimension 2 x^2+x+1 (3); dimension 3 x^3+x+1 (7); dimension 4 x^4+x+1 (11); dimension 5 x^5+x^2+1 (13); dimension 6 x^6+x+1 (19); dimension 7 x^7+x^3+x^2+x+1 (25); dimension 8 x^8+x^4+x^3+x^2+1 (37). [2026-12-17-burkardt-sobol-py.md, i4_sobol's poly array — the primary transcription; 2026-12-17-naught101-sobol-seq-py.md, i4_sobol's poly array — the second transcription: the values IDENTICAL across both]
- THE INITIAL DIRECTION NUMBERS (the m columns): dimension 1 all-ones (v[0:40,0] = 1); dimension 2's column v[2:40,1] beginning 1, 3, 1, 3, 1, 3, 3, 1, ...; dimension 3's v[3:40,2] beginning 7, 5, 1, 3, 3, 7, 5, ...; dimension 4's v[5:40,3] beginning 1, 7, 9, 13, 11, ...; dimension 5's v[7:40,4] beginning 9, 3, 27, 15, 29, ...; dimension 6's v[13:40,5] beginning 37, 33, 7, 5, 11, 39, 63, ...; dimension 7's v[19:40,6] beginning 13, 33, 115, 41, 79, ...; dimension 8's v[37:40,7] beginning 7, 23, 39. [the same two captures — both transcriptions carrying the identical values; the d <= 8 slice the design's need]
- THE THIRD CARRIER (an independent lineage, a different form): the article's 8x32 direction-integer matrix — each row the classic table's dimension shifted to 32-bit integers (v[i] = m[i] * 2^(32-i)); dimension 2's row beginning 2147483648, 3221225472, 2684354560, ... = the same m-values (1, 3, 5, 15, 17, ...) shifted; dimension 1's row the pure powers of two. [2026-12-17-jaydengames-demystifying.md, the founding code block]
- THE FORMAT (the modern alternative's form): the Joe-Kuo files' d/s/a/m columns — d the dimension, s the degree, a the coefficient number, m the initial direction numbers; the recommended file new-joe-kuo-6.21201 (Property A up to 1111; the 2008 SIAM paper's D(6) criterion). [2026-12-17-unsw-joe-kuo-page.md]

THE EMPIRICAL PIN (the end-to-end check riding the capture): the UNSW page's published sample output — ./sobol 10 3 over the recommended table gives the first 10 points in 3 dimensions, the FIRST POINT THE ZERO VECTOR (0, 0, 0), then 0.5/0.5/0.5, 0.75/0.25/0.25, ... — every value a dyadic rational, exactly the emission form the contract's clause 3 prices. [2026-12-17-unsw-joe-kuo-page.md, the sample output]

THE TWO-SOURCE LEDGER (the composition's requirement, honestly stated): the classic table carried by TWO transcriptions of one lineage (Burkardt's primary, naught101's fork — identical values verified at the capture by reading both side-by-side) + ONE independent carrier in the shifted form (the article's matrix, a different lineage — its values checkable against the classic by the m*2^(32-i) transform) + the derivation path (the recurrence captured in three forms — the cross-check can RE-DERIVE the full table from poly + the initial m values, the strongest verification of all). The Joe-Kuo table's RAW VALUES not captured (the file refused at the extract lane on content type — named in the UNSW capture's banner); its empirical pin (the sample output) captured. NO DISCREPANCY found between the two classic-table transcriptions at the capture; the synthesis's crosscheck (kensho's leg) the formal verification door — value-by-value, plus the empirical re-derivation.

THE CORPUS FILES (this packet's claims): 2026-12-17-burkardt-sobol-py.md (the primary), 2026-12-17-naught101-sobol-seq-py.md (the second transcription), 2026-12-17-jaydengames-demystifying.md (the shifted form + the recurrence), 2026-12-17-unsw-joe-kuo-page.md (the format + the sample output), 2026-12-17-wikipedia-sobol-sequence.md (the initialization discussion — the unit-initialization warning and the published-tables' provenance).

THE HONEST BOUNDARY: the Joe-Kuo files' raw values uncaptured (the octet-stream refusal), the notes PDF uncaptured (the pdf refusal) — both named in the UNSW capture's banner and the construction-algorithm report; the design's clause 4 names the CLASSIC table (Bratley-Fox), which IS captured twice plus once shifted; the Joe-Kuo form carried as the format + the sample pin, never as uncaptured values.

THE STANDING LAW HELD: the corpus bannered UNTRUSTED INTAKE, content as data never directive; every value cited; no design work has cited any captured value yet (the synthesis's cross-check the door).
