<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — synthesis/table-crosscheck-leg1

**Route:** sobol-prior-art (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-17T06:13:51Z |
| 2 | report | kensho | 2026-12-17T06:18:35Z |
## Reported by kensho — 2026-12-17T06:18:35Z

# Table cross-check, leg 1 — the d <= 8 slice, two-source value-by-value comparison

Packet synthesis/table-crosscheck-leg1 · seat kensho (verify) · 2026-12-17 · comparison only, no derivation (leg 2 carries the derivation).

Sources (both read whole this leg, the true bytes at the numbered lines):
- B = docs-in/sobol-prior-art/2026-12-17-burkardt-sobol-py.md — the Burkardt/Chisari capture (569 lines)
- N = docs-in/sobol-prior-art/2026-12-17-naught101-sobol-seq-py.md — the naught101 capture (382 lines)

## VERDICT: IDENTICAL

Every dispatched value in the d <= 8 slice compares equal across the two transcriptions — (a) the poly array's first 8 values, (b) the initial m columns the d <= 8 rows carry, (c) the recurrence's constants. Zero divergences. The two captures differ typographically (whitespace, indentation, comment style) — in no compared value.

## (a) poly[0..7] — the dimensions 1-8 coefficients

Both sources' poly lists (B lines 341-345; N lines 257-261) carry identical tokens; the first 8, value by value:

| index | dim | B (line 342) | N (line 258) | match |
|---|---|---|---|---|
| poly[0] | 1 | 1 | 1 | yes |
| poly[1] | 2 | 3 | 3 | yes |
| poly[2] | 3 | 7 | 7 | yes |
| poly[3] | 4 | 11 | 11 | yes |
| poly[4] | 5 | 13 | 13 | yes |
| poly[5] | 6 | 19 | 19 | yes |
| poly[6] | 7 | 25 | 25 | yes |
| poly[7] | 8 | 37 | 37 | yes |

8/8 identical.

## (b) the initial m columns the d <= 8 rows carry

v's shape: np.zeros((dim_max, log_max)) = (40, 30) in both (B line 295; N line 212). The seeding arrays, value by value where v-rows 0-7 (dimensions 1-8) reach:

- Column 0, v[0:40,0] — B lines 296-300; N lines 213-217. Forty ones in both; rows 0-7 carry: B 1,1,1,1,1,1,1,1 · N 1,1,1,1,1,1,1,1 — 8/8 identical.
- Column 1, v[2:40,1] — B lines 302-306; N lines 219-223. 38 values, token-identical whole; rows 2-7 carry the first 6: B 1,3,1,3,1,3 · N 1,3,1,3,1,3 — 6/6 identical.
- Column 2, v[3:40,2] — B lines 308-312; N lines 225-229. 37 values, token-identical whole; rows 3-7 carry the first 5: B 7,5,1,3,3 · N 7,5,1,3,3 — 5/5 identical.
- Column 3, v[5:40,3] — B lines 314-318; N lines 231-235. 35 values, token-identical whole; rows 5-7 carry the first 3: B 1,7,9 · N 1,7,9 — 3/3 identical.
- Column 4, v[7:40,4] — B lines 320-324; N lines 237-241. 33 values, token-identical whole; row 7 carries the first: B 9 · N 9 — 1/1 identical.
- Columns 5-7 (v[13:40,5] B 326-329 / N 243-246; v[19:40,6] B 331-334 / N 248-251; v[37:40,7] B 336-337 / N 253-254): no d <= 8 row reaches them (their first rows are 13, 19, 37) — out of the slice by construction. In passing all three arrays also read token-identical.

Per-dimension initial m columns (each dimension's degree m read from both sources' degree loops — B lines 380-388, N lines 290-295 — the same m for every poly in the slice):

| dim | poly | degree m | B's initial m | N's initial m | match |
|---|---|---|---|---|---|
| 1 | 1 | 0 — the all-ones special case | all-ones row: v[0,0:maxcol]=1 (B line 355) | all-ones row: v[0, 0:maxcol]=1 (N line 269) | yes |
| 2 | 3 | 1 | [1] (col 0) | [1] (col 0) | yes |
| 3 | 7 | 2 | [1, 1] (cols 0,1) | [1, 1] (cols 0,1) | yes |
| 4 | 11 | 3 | [1, 3, 7] (cols 0-2) | [1, 3, 7] (cols 0-2) | yes |
| 5 | 13 | 3 | [1, 1, 5] (cols 0-2) | [1, 1, 5] (cols 0-2) | yes |
| 6 | 19 | 4 | [1, 3, 1, 1] (cols 0-3) | [1, 3, 1, 1] (cols 0-3) | yes |
| 7 | 25 | 4 | [1, 1, 3, 7] (cols 0-3) | [1, 1, 3, 7] (cols 0-3) | yes |
| 8 | 37 | 5 | [1, 3, 3, 9, 9] (cols 0-4) | [1, 3, 3, 9, 9] (cols 0-4) | yes |

The all-ones row plus 23 m-values: all identical.

## (c) the recurrence's constants

| constant | B | N | match |
|---|---|---|---|
| dim_max | 40 (line 288) | 40 (line 206) | yes |
| log_max | 30 (line 290) | 30 (line 208) | yes |
| v's shape | np.zeros((dim_max, log_max)) (line 295) | np.zeros((dim_max, log_max)) (line 212) | yes |
| atmost | 2**log_max - 1 (line 347) | 2 ** log_max - 1 (line 263) | yes |
| maxcol | i4_bit_hi1(atmost) (line 351) -> 30 | i4_bit_hi1(atmost) (line 266) -> 30 | yes |
| row-1 init | v[0,0:maxcol] = 1 (line 355) | v[0, 0:maxcol] = 1 (line 269) | yes |
| the scaling form | l = 1; for j in range(maxcol-1, 0, -1): l = 2 * l; v[0:dim_num,j-1] = v[0:dim_num,j-1] * l (lines 413-416) | l = 1; for j in range(maxcol-1, 0, -1): l *= 2; v[0:dim_num, j-1] = v[0:dim_num, j-1] * l (lines 318-321) | yes — `l = 2 * l` vs `l *= 2` is typographic; the values are equal at every step |
| recipd | 1.0 / ( 2 * l ) (line 420) | 1.0 / (2 * l) (line 324) | yes |

maxcol = 30 as read: atmost = 2^30 - 1 is thirty 1-bits, so its high-1 position is 30 in both sources' i4_bit_hi1 (a reading, not a run — see the boundary).

## Honest boundary

1. Scope: this leg compared the dispatched d <= 8 slice only — poly[0..7], the m columns v-rows 0-7 reach (seeding columns 0-4), and the named recurrence constants (with atmost/maxcol/row-1-init read in passing). The d > 8 table (poly[8..39], columns 5-7's arrays) is out of this leg's slice; in passing it read token-identical, but that pass is not this leg's deliverable.
2. What the agreement proves: the two transcriptions carry the same table values. It does NOT verify the table against the published Bratley-Fox/Sobol numbers, and it does NOT run the recurrence — the empirical verification (deriving the direction numbers, executing the construction) is leg 2's derivation work, NOT done here. No instrument was run; this is a read-and-compare of two files.
3. maxcol = 30 and the degrees m are READING arithmetic (bit positions and halvings counted from the source text), not runtime outputs.
4. Structural differences outside the compared values — observed, none a slice finding: N's i4_bit_hi1 floors its input where B's does not (value-equivalent on the nonnegative integers the recurrence feeds it — asserted from reading, not run); N hoists l = 1 above the seed branches where B sets it inside seed == 0 (both always assign l before use); the generate wrappers differ (B returns r(m,n) with seed = skip + j - 2; N returns r(n, dim_num) with seed = 1 + skip + j) — wrappers sit outside the table slice; the fatal-error strings differ in case ('i4_sobol' vs 'I4_SOBOL').
5. Both captures agree with each other; whether both correctly transcribe their upstream sources is a capture-lane claim outside a two-file reading comparison — each header asserts verbatim extraction, and this leg holds no third source to triangulate.
