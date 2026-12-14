<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — inclusions/bootstrap

**Route:** kepric-calculate-0-4-0 (executing) | **Events:** 2 | **Reports:** 1

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-14T19:08:22Z |
| 2 | report | jikko | 2026-12-14T19:35:36Z |
## Reported by jikko — 2026-12-14T19:35:36Z

BOOTSTRAP BUILD REPORT (jikko, packet inclusions/bootstrap, 2026-12-14)

STATUS: PRIMARY ACT COMPLETE — bootstrap landed as the engine's 32nd op, its KAT rows landing WITH the code, the census riders truthed at 32 THIS increment (the battery lands whole-green — no interim red). The battery fired through this pack's test instrument at the grown count: 154 rows — 154 PASSED, 0 FAILED (the prior sitting's 142 + this increment's 12, the dispatch's priced ~154 exact). ruff: "All checks passed!" (zero findings, tree-wide); pyright: "0 errors, 0 warnings, 0 informations" (the 0/0/0 bar held; no ignore landed anywhere).

THE LANDED CONTRACT (keikaku's composition, fixed-and-named):
- THE RESAMPLER — shuffle's own required-seed seam reused IN-FORM: random.Random(seed) (engine.py:1567) the same seeded-stream machinery shuffle rides (engine.py:1370), the seed's shape pre-check at THIS door the teaching block in shuffle's own words (engine.py:1545-1560: "the seed is REQUIRED... via derive-seed"), then _require_int (its cap block the single print, the short-circuit silent). THE SEED REQUIRED BY LAW — no RNG-without-seed op entered the engine; the resample stream a pure function of the seed.
- THE STATISTICS SURFACE: mean and median first — the statistic named as the arg (--statistic) over _require_enum's vocabulary gate (engine.py:1501, the --form enum precedent); an unknown statistic name refuses loudly ("outside the legal vocabulary"); each resample's statistic computed by the SAME stdlib call the standalone op fires (statistics.fmean / statistics.median, engine.py:1571-1574 — same bytes by construction).
- THE PERCENTILE CI THE RESULT'S HEART: [lo, hi] via _emit_pair (engine.py:1579 — wilson's precedent, the pair form), the bounds the ((1-level)/2)- and ((1+level)/2)-quantiles of the B resample statistics by the (n-1)-based linear interpolation the quantile op fixed — carried as the new helper _quantile_at (engine.py:1439-1456, five-field docstring, THE METHOD FIXED). BCa PARKED at its named trigger, named in the handler's docstring (engine.py:1477-1479) — never this increment.
- THE B*N PRE-GATE: _BOOTSTRAP_ELEMENT_CEILING = 10000000 (engine.py:519) + _gate_bootstrap (engine.py:522-554) — the binom-test pre-gate's form, its second application (the memory-DoS class): the work bound B*n (resamples x data length) refused loudly BEFORE the first draw (engine.py:1564-1566), the article's own scale (B=2000 at n=200, B*n = 400000) fitting the ceiling with headroom.
- DETERMINISM ABSOLUTE: same values + statistic + B + level + seed -> the same bytes — the KAT determinism re-run pair pins it (both rows green on the FIRST fire; the different-seed row verified distinct at landing: seeds 42/43 on [1.5,2.25,3.125,4.5,5.75,6.5,7.125,8.25,9.5,10.75] B=200 level=0.95 produce different [lo, hi] bytes).

THE REFUSAL SET (every priced class landed with its KAT row): (1) the missing/invalid seed — the teaching block, shuffle's own shape; (2) B non-integer (the int contract) or B <= 0 ("a non-positive resample count", engine.py:1523-1531); (3) the B*n work bound past the compute-cost ceiling — the pre-gate, BEFORE any run; (4) the statistic outside the vocabulary (mean | median); (5) the empty array and (6) the finiteness contract — both riding _require_numeric_array's existing doctrine; (7) the n=1 degenerate — a single observation's every resample is itself (engine.py:1507-1519); (8) the level non-numeric (the type contract) or outside (0, 1) — at 0 the degenerate point, at 1 the certainty claim an empirical resample distribution cannot make (engine.py:1536-1544).

FILES TOUCHED:
- src/kepric_calculate/engine.py — the module head truthed at 32 (:21-24 THE RULED SHAPE; :65-70 the REFUSALS domain list grown with bootstrap's classes; :77-84 the INCLUSIONS PROVENANCE "bootstrap LANDED second... 30 -> 31 -> 32 here"); _BOOTSTRAP_ELEMENT_CEILING + _gate_bootstrap in the pre-gate cluster after _gate_binom_test (:519-554); _quantile_at + _cmd_bootstrap after _cmd_find_peaks (:1439-1579); the parser entry (:1733-1741, registered after find-peaks, the wrapped --level argument under the 120 line-length law) + the parser description truthed (:1586-1590).
- tests/test_kat.py — the derivation helpers _trace_value (:124-131) + _bootstrap_ci (:133-161) in the top helper block (the in-process re-derivation: the same seeded stream, the same stdlib calls, the (n-1) interpolation restated, the pair emission's int coercion mirrored); the 4 derived tests after test_find_peaks_determinism (:628, :648, :680, :698); the 8 refusal rows in _REFUSALS (the bootstrap block after the find-peaks rows, :369-433).
- README.md:82 — "All 31 ops" -> "All 32 ops"; "census-checked at 31:" -> "census-checked at 32:"; `kepric_bootstrap` appended after `kepric_find_peaks` (32 names, set-equal the live catalog — the red-row class the find-peaks sitting ruled never repeated: the riders land WITH the build).
- src/kepric_calculate/mcp/catalog.py — _EXPECTED_TOOL_COUNT 32; the _ENUMS statistic constraint ("bootstrap": {"flag": "statistic", "values": ["mean", "median"]}); the usage-guidance entry ("The seeded percentile CI — use kepric_derive_seed for the seed; proportions ride kepric_wilson." — the walk's guard requires it); every count claim truthed (the module docstring, "not 32 registrations", the census's doctrine text).
- src/kepric_calculate/mcp/serve.py — the docstring counts at 32 (:1, :3, :293-294); the _ENUM_ANNOTATIONS entry ("mean", "median"): Literal["mean", "median"] (required — the adapter's static forms, else the registration refuses).
- src/kepric_calculate/mcp/__main__.py — the docstring counts at 32.
- tests/test_mcp.py — the census pins truthed at 32 (the marker constant "census-checked at 32:", len(tools) == 32, the docstring truths at :6, :9, :29, :32, :71-73, :659-663, :686-696).

THE KAT ROWS LANDED (12 — the priced ~10-12): the positives: test_bootstrap_mean_ci_derived (the [lo, hi] pair re-derived in-process, the shuffle row's own form, carrying the CI-bounds-sane assert lo <= point <= hi), test_bootstrap_median_ci_derived (the article's own example class, same derivation + sanity), test_bootstrap_determinism_same_seed (the IDENTICAL RE-RUN bytes), test_bootstrap_different_seed_different_stream (a different seed, different bytes — verified distinct at landing, the engine's determinism making the pin permanent); the refusals (8 rows): B=0, statistic=mode, level=1, seed=abc, values=[7] (the n=1 degenerate), values=[] (empty), values=[1,NaN,3] (finiteness), B=1000001 at n=10 (the B*n pre-gate — refused BEFORE the run, the row instant).

THE BATTERY: 154/154 GREEN (142 + 12) — the count the dispatch's priced ~154 exact. ruff: "All checks passed!"; pyright: "0 errors, 0 warnings, 0 informations".

THE READ-BACK: the built code re-read — the handler's five-field docstring verified at engine.py:1462-1500 (Purpose / Refuses when / Re-run / Touches / Provenance, the fixed method and the BCa parking named); the parser entry verified at :1733-1741 (five required flags: values, statistic, B, level, seed — the full experiment recipe the trace line carries); the seam reuse verified BY READING: the same random.Random(seed) machinery shuffle rides (engine.py:1567 against shuffle's :1370), the seed door's teaching block verbatim in shuffle's form (:1545-1560).

NOT DONE (the honest boundary): the version literal untouched (0.3.0 — the records stage's bump); AGENTS.md's pack-routing row untouched (cycle-generated — the scaffold regen's act, never a hand edit); the wrapper channel's tool schema at this seat still serves the pre-build op set (the regen the records stage's act); BCa and the future distribution-draw lane parked at their named triggers (the sampler this increment lands is their stack point).
