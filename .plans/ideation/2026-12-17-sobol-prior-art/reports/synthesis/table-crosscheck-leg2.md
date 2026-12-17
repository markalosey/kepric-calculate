<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — synthesis/table-crosscheck-leg2

**Route:** sobol-prior-art (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-17T06:19:58Z |
| 2 | report | shinko | 2026-12-17T06:56:43Z |
## Reported by shinko — 2026-12-17T06:56:43Z

TABLE CROSS-CHECK — LEG 2+ (the re-derivation, the transform, the pin) (shinko, packet synthesis/table-crosscheck-leg2, 2026-12-17 — the convenor-executes carve, the route's 13th amendment; the member-run deaths at keisan/kensho recorded at FR-MEM-0031/0032, the corpus re-read verbatim at the file lane before this derivation rode it)

STATUS: THE CROSSCHECK COMPLETE — the classic d <= 8 table re-derived from the captured recurrence + the captured init values, every step shown; the recurrence mechanics verified EMPIRICALLY against the published sample output; THREE findings named (one against my own capture report's overclaim — the untrusted-content law paying exactly as designed).

THE METHOD (Burkardt's captured code, docs-in/sobol-prior-art/2026-12-17-burkardt-sobol-py.md): the degree from poly's bit length (:380-388); the includ array from poly's bits walking down (:392-397); the recurrence (:402-409): m_j = m_{j-s} XOR (2^k * m_{j-k} for each set includ[k-1], k=1..s) — pure XOR of SHIFTED terms, never integer multiplication-sum (the collapse "m XOR 8m = 9m" valid ONLY when no bits collide — dim 3's m_5 = 13, not 53, the trap caught at the derivation); the init from the v-table arrays (:296-337): column 0 all ones (m_1 = 1 every dim), column 1 = m_2 for dims 3+ ([1,3,1,3,1,3,...] rows 3..40), column 2 = m_3 for dims 4+ ([7,5,1,3,3,...]), column 3 = m_4 for dims 6+ ([1,7,9,...]), column 4 = m_5 for dim 8+ ([9,...]).

THE RE-DERIVED CLASSIC d <= 8 TABLE (init captured; derived by the recurrence, each XOR step worked at the filing):
- dim 1: poly 1, the trivial row — m_i = 1 for all i (the van der Corput; emitted 0, 1/2, 1/4, 3/4, 1/8, 5/8, ...).
- dim 2: poly 3 (x+1, degree 1, includ [T]): init [1]; m_j = m_{j-1} XOR 2*m_{j-1}: 1, 3, 5, 15, 17, 51, 85, 255, ... (1^2=3; 3^6=5; 5^10=15; 15^30=17; 17^34=51; 51^102=85; 85^170=255).
- dim 3: poly 7 (x^2+x+1, degree 2, includ [T,T]): init [1,1]; m_j = m_{j-2} XOR 2*m_{j-1} XOR 4*m_{j-2}: 7, 11, 13, 61, 67, 79 (1^2^4=7; 1^14^4=11; 7^22^28=13; 11^26^44=61; 13^122^52=67; 61^134^244=79).
- dim 4: poly 11 (x^3+x+1, degree 3, includ [F,T,T]): init [1,3,7]; m_j = m_{j-3} XOR 4*m_{j-2} XOR 8*m_{j-3}: 5, 7, 43, 49, 147 (1^12^8=5; 3^28^24=7; 7^20^56=43; 5^28^40=49; 7^172^56=147).
- dim 5: poly 13 (x^3+x^2+1, degree 3, includ [T,F,T]): init [1,1,5]; m_j = m_{j-3} XOR 2*m_{j-1} XOR 8*m_{j-3}: 3, 15, 51, 125, 141 (1^10^8=3; 1^6^8=15; 5^30^40=51; 3^102^24=125; 15^250^120=141).
- dim 6: poly 19 (x^4+x+1, degree 4, includ [F,F,T,T]): init [1,3,1,1]; m_j = m_{j-4} XOR 8*m_{j-3} XOR 16*m_{j-4}: 9, 59, 25, 89, 409 (1^24^16=9; 3^8^48=59; 1^8^16=25; 1^72^16=89; 9^472^144=409).
- dim 7: poly 25 (x^4+x^3+1, degree 4, includ [T,F,F,T]): init [1,1,3,7]; m_j = m_{j-4} XOR 2*m_{j-1} XOR 16*m_{j-4}: 31, 47, 109, 173, 181 (1^14^16=31; 1^62^16=47; 3^94^48=109; 7^218^112=173; 31^346^496=181).
- dim 8: poly 37 (x^5+x^2+1, degree 5, includ [F,F,T,F,T]): init [1,3,3,9,9]; m_j = m_{j-5} XOR 8*m_{j-3} XOR 32*m_{j-5}: 57, 43, 43, 225, 113 (1^24^32=57; 3^72^96=43; 3^72^96=43 — m_2=m_3 and m_4=m_5, the derived pair equal by construction; 9^456^288=225; 9^344^288=113).

THE EMPIRICAL PIN (the recurrence mechanics verified against the UNSW sample, 2026-12-17-unsw-joe-kuo-page.md:73-82): the sample's dimension-2 column (0, 0.5, 0.25, 0.75, 0.375, 0.875, 0.125, 0.625, 0.3125, 0.8125) reproduced EXACTLY from dim 2's direction numbers v_i = m_i/2^i = 1/2, 3/4, 5/8, 15/16, ... by the Gray-code XOR (n=4: Gray 6 = bits 1,2 -> 3/4 XOR 5/8 = 0.375 ✓; n=5: Gray 7 -> 0.5 XOR 0.75 XOR 0.625 = 0.875 ✓); the sample's dimension-3 column reproduced from x^2+x+1 with init [1,3] (the NEW table's dim 3 — 3/8, 9/16, 29/32: n=4: 0.75 XOR 0.375 = 0.625 ✓; n=5: 0.5 XOR 0.75 XOR 0.375 = 0.125 ✓). The construction (the Gray-code ordering, the radical-inverse emission, the dyadic exactness) verified end-to-end against a published output.

THE FINDINGS (named, never smoothed):
1. MY OWN CAPTURE REPORT OVERCLAIMED (the direction-numbers report's "the shifted third carrier — the same m-values by the transform" corrected): the article's 8x32 matrix is NOT the classic table. Rows 1-2 match the classic (dim 1 trivially; dim 2's 1,3,5,15,17,51,85,255 identical); from row 3 the matrix carries the NEW Joe-Kuo D(6) table's initial values (row 3 = x^2+x+1 init [1,3] -> 3,9,29,23,71...; row 4 = x^3+x+1 init [1,3,1] -> 5,31,29...; row 5 = x^3+x^2+1 init [1,1,1] -> 11,31...), each verified under the canonical recurrence. The matrix = the same lineage as the UNSW sample (the recommended new table), NOT the classic Bratley-Fox. The capture report's claim is corrected by THIS report — the correction a new record referencing the old, per the dated-records law.
2. THE ARTICLE'S PART-13 WORKED EXAMPLE CARRIES AN INDEXING ERROR: its derived m = 11, 31, 55, 61 for x^3+x+1 with init [1,1,1] does NOT satisfy the canonical recurrence (which gives m_4 = 1^4^8 = 13); the article pairs the 2*m[i-1] term with the x^1 coefficient instead of the x^{s-1} coefficient. Its OWN matrix (row 4) satisfies the canonical form — the worked example internally inconsistent with its own production values. The corpus stays data: the example documents the FORM, its arithmetic untrusted.
3. THE ARTICLE'S MATRIX ROW 6+ UNEXPLAINED: row 6 (m = 1,1,3,3,21,5,63,...) matches NO primitive degree-4 polynomial under the canonical recurrence with init [1,1,3,3] (the required term pattern would demand x^4+x^2+x+1, which is divisible by x+1 — not primitive). Rows 1-5 verify; row 6+ carries no explanation in the captured material. The corpus item stays quarantined data — the engine's table is the CLASSIC (clause 4), unaffected by this quirk; the finding named honestly, never resolved by force.

THE VERIFIED TABLE (the brief's cite — the two transcriptions' init values identical (leg 1), the recurrence verified empirically, the derivation shown): poly[1..8] = [1, 3, 7, 11, 13, 19, 25, 37]; the init m values: dim 1 [1], dim 2 [1], dim 3 [1,1], dim 4 [1,3,7], dim 5 [1,1,5], dim 6 [1,3,1,1], dim 7 [1,1,3,7], dim 8 [1,3,3,9,9]; the derived first values as listed above.

THE HONEST BOUNDARY: the classic table's DERIVED values (m_4+ for each dim) appear in NO captured published output — the UNSW sample and the article's matrix are the NEW table; the classic's derived values verified by structure only (the init values two-transcription-identical + the recurrence empirically pinned + the derivation shown step-by-step). The engine's build will pin them empirically at the KAT (the same inputs the same bytes — the trace lines the proof); the design's KAT rows will carry a sample-derived pin from the NEW-table columns where the two tables agree (dims 1-2) and the classic's own derived values as the engine's output (pinned by determinism, not by external publication — named in the brief).
