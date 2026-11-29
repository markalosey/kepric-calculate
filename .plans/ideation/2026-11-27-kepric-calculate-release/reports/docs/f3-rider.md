<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — docs/f3-rider

**Route:** kepric-calculate-release (done) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-11-29T18:45:53Z |
| 2 | report | jikko | 2026-11-29T18:49:01Z |
## Reported by jikko — 2026-11-29T18:49:01Z

docs/f3-rider REPORT (jikko, 2026-11-29 — the F3 doc rider, one act, complete): THE OLD ROW (README.md:122, pre-patch): "| `binom-test` | the exact binomial tail p of k in n at p (one or two sided) |". THE NEW ROW (README.md:122, post-patch): "| `binom-test` | the exact binomial tail p of k in n at p (one or two sided); two-sided = the likelihood method — the sum of P(X = j) over ALL j with P(X = j) <= P(X = k), capped at 1; the exact-int lane's n within the compute-cost ceiling (n <= 10000) |". THE ENGINE HELP LINES MIRRORED (every clause traced to the engine's own words, no paraphrase beyond them): engine.py:1432 the subparser help "the exact binomial tail p of k in n at p (one or two sided)" — the base clause kept verbatim; engine.py:943-945 the handler docstring's Purpose "two-sided = the likelihood method — the sum of P(X = j) over ALL j with P(X = j) <= P(X = k), capped at 1" — mirrored verbatim; engine.py:955-956 the docstring's Refuses-when — the lane's name mirrored ("the exact-int lane's n ... the compute-cost ceiling"); engine.py:461 + :479-480 the pre-gate constant _BINOM_TEST_EXACT_CEILING = 10000 + the mis-hint's Expected line "...(n within the compute-cost ceiling: n <= 10000)" — the value and the within-phrase mirrored. THE READ-BACK (the mandatory post-apply read): the row's new bytes at :122 byte-identical to the composed row; the neighbors untouched (:120 quantile, :121 wilson, :123 normal-cdf, :124 normal-ppf all byte-identical to the pre-patch read); the table's 30 rows (:103-:132) carry exactly one changed row; the total line count unchanged (135 before, 135 after) — one row replaced in place via the standard context-carrying replace hunk (removed row + added row between context rows; no zero-count insert); one hunk, one file: README.md only, nothing else on disk touched. THE NOTE (named here, never in the README): the PyPI description trails by design — the index's 0.2.0 description is frozen at its publish; this truth shows at the next release. NOT DONE, HONESTLY: no lint/test fired (a markdown row carries no static bars; verification is the coordinator's instruments, kensho the second eyes); the derived wrapper's stale binom-test view (.opencode/scripts/calculate.py — the known first-view divergence) was not touched — its reconciliation is the standing named fork (the family ask's lane), not this act's lane.
