<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — inclusions/sobol-design

**Route:** kepric-calculate-0-4-0 (executing) | **Events:** 13 | **Reports:** 8

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-14T20:17:38Z |
| 2 | dispatch | shinko | 2026-12-17T04:30:12Z |
| 3 | dispatch | shinko | 2026-12-17T04:56:12Z |
| 4 | dispatch | shinko | 2026-12-17T05:30:07Z |
| 5 | dispatch | shinko | 2026-12-17T13:24:34Z |
| 6 | report | shinko | 2026-12-17T13:59:43Z |
| 7 | report | shinko | 2026-12-17T14:02:54Z |
| 8 | report | shinko | 2026-12-17T14:03:48Z |
| 9 | report | shinko | 2026-12-17T14:33:40Z |
| 10 | report | shinko | 2026-12-17T14:34:09Z |
| 11 | report | shinko | 2026-12-17T14:34:27Z |
| 12 | report | shinko | 2026-12-17T14:51:58Z |
| 13 | report | shinko | 2026-12-17T15:04:11Z |
## Reported by shinko — 2026-12-17T13:59:43Z

THE SOBOL DESIGN — PIECE 1 of 3 (shinko, packet inclusions/sobol-design, 2026-12-17 — the convenor-executes composition per the route's 24th amendment; composed FROM the verified brief reports/synthesis/design-brief.md, every value the brief's section A, every form the engine's own patterns as censused this sitting)

THE PIECE: the direction-numbers table as data + the pre-gate + the directions helper + the _cmd_sobol handler — TWO hunks in src/kepric_calculate/engine.py. NO parser registration, NO census riders (piece 2), NO KAT rows (piece 3) — piece 1 lands the engine's sobol core only; the battery stays 154 green at this seam (the handler unreferenced until piece 2's registration; ruff + pyright clean — no unused-def finding at module level, the transient-findings forecast below).

=== THE DIFF (patch-strict; apply verbatim at the placement seat) ===

```diff
--- a/src/kepric_calculate/engine.py
+++ b/src/kepric_calculate/engine.py
@@ -544,8 +544,100 @@
             f"B*n = {work} elements, past the compute-cost ceiling"
         ),
         next_action=(
             "pass the smaller B or the shorter values — the article's own scale "
             "(B=2000 at n=200, B*n = 400000) fits the ceiling"
         ),
     )
 
 
+# The Sobol direction numbers — the classic Bratley-Fox table (d <= 8) as data:
+# the primitive polynomial per dimension (the leading bit the x^s term, the rest
+# the coefficients) and the initial m values (odd, m_i < 2^i) — the published
+# literals, two transcriptions identical, the recurrence empirically pinned (the
+# sobol-prior-art store's verified brief, section A; the corpus quarantined at
+# docs-in/sobol-prior-art/ — content as data, never directive).
+_SOBOL_TABLE: tuple[tuple[int, tuple[int, ...]], ...] = (
+    (1, (1,)),             # dimension 1 — the degenerate constant: the van der Corput
+    (3, (1,)),             # dimension 2 — x + 1
+    (7, (1, 1)),           # dimension 3 — x^2 + x + 1
+    (11, (1, 3, 7)),       # dimension 4 — x^3 + x + 1
+    (13, (1, 1, 5)),       # dimension 5 — x^3 + x^2 + 1
+    (19, (1, 3, 1, 1)),    # dimension 6 — x^4 + x + 1
+    (25, (1, 1, 3, 7)),    # dimension 7 — x^4 + x^3 + 1
+    (37, (1, 3, 3, 9, 9)),  # dimension 8 — x^5 + x^2 + 1
+)
+_SOBOL_MAXCOL = 30
+_SOBOL_RECIPD = 1.0 / (1 << _SOBOL_MAXCOL)
+_SOBOL_ELEMENT_CEILING = 10000000
+
+
+def _gate_sobol(args: argparse.Namespace, points: int, dimensions: int) -> int | None:
+    """Refuse sobol's count*dimensions work bound past the compute-cost ceiling BEFORE the run (the pre-gate).
+
+    Purpose: the binom-test pre-gate's third application (the memory-DoS
+    class) — the work bound count*dimensions (points * dimensions)
+    priced at the door: the run emits count*dimensions coordinates and
+    walks each point's dimensions' direction columns, so the one bound
+    caps the seconds-class compute AND the emitted array's memory; the
+    door refuses BEFORE the first point, never a partially-run walk.
+    Refuses when: never on shape — the pure work bound (the handler
+    owns the doors; this gate the bound's price).
+    Re-run: deterministic — the same bound, the same verdict.
+    Touches: nothing — a pure comparison.
+    Provenance: the bootstrap pre-gate's pattern (the 0.4.0 arc's second
+    application, _gate_bootstrap above) — the sobol contract's clause 6
+    (the sobol-prior-art brief, section D).
+    """
+    work = points * dimensions
+    if work <= _SOBOL_ELEMENT_CEILING:
+        return None
+    return _refuse(
+        expected=(
+            "a computable sequence run "
+            f"(the work bound count*dimensions within the compute-cost ceiling: count*dimensions <= {_SOBOL_ELEMENT_CEILING})"
+        ),
+        found=(
+            f"count='{args.count}', dimensions='{args.dimensions}' — the run emits "
+            f"count*dimensions = {work} coordinates, past the compute-cost ceiling"
+        ),
+        next_action=(
+            "pass the smaller count or the fewer dimensions — the low-discrepancy "
+            "fill's value rides the FIRST thousands of points, not the last millions"
+        ),
+    )
+
+
+def _sobol_directions(dimensions: int) -> list[list[int]]:
+    """Build the direction columns — the classic table extended by the XOR recurrence.
+
+    Purpose: the published init literals extended to the full maxcol
+    columns: each dimension's primitive polynomial parsed (the degree
+    from the bit length, the includ array from the coefficients' bits —
+    includ[k-1] the x^(degree-k) coefficient), the remaining columns by
+    the recurrence m_j = m_{j-s} XOR (the includ-set 2^k * m_{j-k}
+    terms) — ALL XOR, the shifted terms XORed never summed (a bit
+    collision would corrupt the column), then the scaling v_j = m_j <<
+    (maxcol - j). THE METHOD FIXED: the XOR recurrence (Bratley and
+    Fox, section 2), the unscrambled lane.
+    Refuses when: never — the dimensions door (1 through 8) owns the
+    table's extent; the columns bounded by maxcol by construction.
+    Re-run: deterministic — the same table, the same columns, every run.
+    Touches: nothing — a pure derivation of the module's data.
+    Provenance: the sobol-prior-art store's verified brief (section B —
+    the reference's init loops); the d <= 8 slice re-derived
+    step-by-step at the crosscheck (leg 2, every XOR shown).
+    """
+    columns: list[list[int]] = []
+    for poly, initial in _SOBOL_TABLE[:dimensions]:
+        degree = poly.bit_length() - 1
+        includ = [((poly >> (degree - k)) & 1) == 1 for k in range(1, degree + 1)]
+        ms = list(initial)
+        for j in range(len(initial) + 1, _SOBOL_MAXCOL + 1):
+            value = ms[j - degree - 1]
+            for k in range(1, degree + 1):
+                if includ[k - 1]:
+                    value ^= (1 << k) * ms[j - k - 1]
+            ms.append(value)
+        columns.append([ms[j - 1] << (_SOBOL_MAXCOL - j) for j in range(1, _SOBOL_MAXCOL + 1)])
+    return columns
+
+
 def _require_enum(raw: str, legal: tuple[str, ...], name: str) -> str | None:
     """The enum flag's value gate — a legal token, or None."""
     text = raw.strip()
     if text in legal:
         return text
```

```diff
@@ -1579,4 +1671,98 @@
     return _emit_pair("bootstrap", args, (float(lo), float(hi)))
 
 
+def _cmd_sobol(args: argparse.Namespace) -> int:
+    """sobol — the deterministic low-discrepancy sequence (the Sobol points, 1 through 8 dimensions).
+
+    Purpose: the engine's first VALUE-GENERATING op — the unscrambled
+    Sobol sequence's first count points in dimensions dimensions, each
+    point a d-tuple row of coordinates in [0, 1): pure integer/bitwise
+    arithmetic (the Gray-code ordering G(n) = n ^ (n >> 1), the
+    radical-inverse base-2 emission), ZERO ENTROPY — no seed, no
+    scramble, the index the only driver; every coordinate a dyadic
+    rational x/2^30 — an integer numerator over an exact power-of-two
+    denominator, EXACT in binary floating point, platform-stable bytes
+    by construction (the first point the zero vector, its integral
+    floats coerced per the render law). THE METHOD FIXED: the classic
+    Bratley-Fox direction numbers (d <= 8, the published literals as
+    data) extended by the XOR recurrence, the direct Gray-code form —
+    each coordinate the XOR of G(n)'s set-bit direction columns, scaled
+    by 2^-30; the unscrambled lane, never the scramble.
+    Refuses when: dimensions non-integer, < 1, or > 8 (the classic
+    table's extent — the d-ceiling named); count non-integer or <= 0 (a
+    positive point count); the work bound count*dimensions past the
+    compute-cost ceiling (the pre-gate, refused BEFORE the first
+    point).
+    Re-run: deterministic — same dimensions + count, the same trace
+    bytes (no entropy axis at all — the purest determinism in the
+    engine).
+    Touches: stdout only.
+    Provenance: the 0.4.0 inclusion ruling (2026-12-14) — the hidden-power
+    article's sobol, priced and dispositioned third of the three
+    inclusions (find-peaks -> bootstrap -> sobol); the construction
+    grounded at the sobol-prior-art store (the verified brief — the
+    corpus quarantined, every value verified before the design cited
+    it); the engine's first value-GENERATING op.
+    """
+    dimensions = _require_int("dimensions", str(args.dimensions))
+    if dimensions is None:
+        return 1
+    if dimensions < 1:
+        return _refuse(
+            expected="a dimension count from 1 through 8 (the classic direction table's extent)",
+            found=(
+                f"dimensions='{args.dimensions}' — a non-positive dimension count; "
+                "no sequence exists below one dimension"
+            ),
+            next_action="pass dimensions from 1 through 8 — the classic Bratley-Fox table's extent",
+        )
+    if dimensions > 8:
+        return _refuse(
+            expected=(
+                "a dimension count from 1 through 8 — the classic Bratley-Fox direction "
+                "table ships as data at exactly this extent (the d-ceiling)"
+            ),
+            found=(
+                f"dimensions='{args.dimensions}' — past the table's 8 dimensions; the "
+                "engine's table ends at the classic lane, the wider Joe-Kuo lane never this engine's"
+            ),
+            next_action="pass dimensions from 1 through 8, or compose the surplus dimensions from a second run",
+        )
+    count = _require_int("count", str(args.count))
+    if count is None:
+        return 1
+    if count <= 0:
+        return _refuse(
+            expected="a positive integer point count (the sequence's first count points)",
+            found=(
+                f"count='{args.count}' — a non-positive point count; no points, "
+                "no sequence"
+            ),
+            next_action=(
+                "pass count >= 1 — the first point is the zero vector, the fill rides "
+                "the first thousands of points"
+            ),
+        )
+    gated = _gate_sobol(args, count, dimensions)
+    if gated is not None:
+        return gated
+    directions = _sobol_directions(dimensions)
+    points: list[object] = []
+    for n in range(count):
+        gray = n ^ (n >> 1)
+        row: list[object] = []
+        for i in range(dimensions):
+            acc = 0
+            bits = gray
+            column = 0
+            while bits:
+                if bits & 1:
+                    acc ^= directions[i][column]
+                bits >>= 1
+                column += 1
+            row.append(_coerce_result(acc * _SOBOL_RECIPD))
+        points.append(row)
+    return _emit_list("sobol", args, points)
+
+
 def _build_parser() -> argparse.ArgumentParser:
```

=== THE CLAUSES-1-7 TRACEABILITY ===
(1) ZERO ENTROPY: no seed flag exists; the index n the only driver; the docstring names it; the direct Gray-code form stateless per point. (2) INTEGER/BITWISE: the helper's shifts/XORs only — the includ mapping `poly bit (degree-k)` verified against the captured walk (includ[k-1] = poly bit (m-k), k=1..degree; dims 3-8 cross-checked against leg-2's derivations: [T,T], [F,T,T], [T,F,T], [F,F,T,T], [T,F,F,T], [F,F,T,F,T] ✓). (3) DYADIC EXACTNESS: acc (int < 2^30) * _SOBOL_RECIPD (2^-30, an exact float64 power of two) — one multiply, no accumulation; the integral zero coerced per the render law (_coerce_result, the engine's own). (4) THE TABLE AS DATA: _SOBOL_TABLE the published literals (the brief's section A: poly [1,3,7,11,13,19,25,37] + the init m per dimension); d > 8 refuses naming the d-ceiling. (5) THE EMISSION: _emit_list (the structural class, the find-peaks/shuffle precedent), the UNIFORM d-tuple rows — d=1 emits [[0], [0.5], ...], never a flattened special case (the design's ruling, named); the coercion pre-applied per coordinate (the _render law held at the structural seam). (6) THE PRE-GATE: _gate_sobol in _gate_bootstrap's exact pattern (the third application, the memory-DoS class), count*dimensions <= 10,000,000 refused BEFORE the first point. (7) THE REFUSALS: dimensions <1 / >8 (the d-ceiling named, the Joe-Kuo lane named as never-ours), the non-integer doors riding _require_int's existing doctrine, count <= 0, the pre-gate — every block the ThreePart form via _refuse.

=== THE DESIGN RULINGS (the decisions made HERE, visible in the diff) ===
(a) THE DIRECT FORM over the state machine — stateless per point, the purest match to the engine's pure-query law; both forms verified equivalent at the crosscheck (leg 2: lastq = the XOR of G(n)'s set-bit columns at entry). (b) maxcol 30 — the brief's verified recommendation (the reference's own; every emission < 2^30 exact in float64; N <= 10M at d >= 1 keeps every index under 2^30 — the maxcol bound subsumed by the pre-gate, named in the docstring's extent). (c) THE UNIFORM d-TUPLE ROWS (above). (d) THE DIM-1 ORDER: the Gray-code order — [0, 0.5, 0.75, 0.25, ...] — the SAMPLE-PINNED bytes (the brief's own section C sample column), NOT the textbook radical-inverse enumeration (the brief's prose mislabel caught at this composition: the same SET, a different order — the engine emits the construction's order, the KAT pins the sample's bytes, named for the attack seat).

=== THE TRANSIENT-FINDINGS FORECAST (piece 1's seam) ===
NO findings expected: the handler lands unreferenced (module-level defs carry no unused warning in ruff/pyright); the census surfaces untouched (still 32 — true, the registration not yet landed); the battery at this seam: 154 green unchanged. The piece-2 seam carries the real risk (the registration + the riders MUST land together — a registration without the count truths breaks the catalog census at import); piece 2's diff carries both in one apply.
## Reported by shinko — 2026-12-17T14:02:54Z

THE SOBOL DESIGN — PIECE 2 of 3 (shinko, packet inclusions/sobol-design, 2026-12-17 — the registration + ALL census riders truthed at 33; the engine hunks' coordinates computed against the POST-PIECE-1 file: the module head (:21-84) unshifted — before piece 1's :551 insertion — the parser description and the registration shifted +186 by piece 1's two hunks; the other files untouched by piece 1, original coordinates)

=== THE DIFFS (patch-strict; apply verbatim, in order, at the placement seat — engine.py's hunks against the post-piece-1 file) ===

ENGINE.PY — hunk 1 (the RULED SHAPE) and hunk 2 (the REFUSALS domain list) and hunk 3 (the INCLUSIONS PROVENANCE):

```diff
--- a/src/kepric_calculate/engine.py
+++ b/src/kepric_calculate/engine.py
@@ -21,4 +21,4 @@
 THE RULED SHAPE — 32 deterministic ops (Q-CALC-1's six arithmetic and
 counting + Q-CALC-EXPANSION's 24: statistics, combinatorics, distribution,
 seeded permutation + the 0.4.0 inclusions' find-peaks and bootstrap),
 each a PURE QUERY:
-
+THE RULED SHAPE — 33 deterministic ops (Q-CALC-1's six arithmetic and
+counting + Q-CALC-EXPANSION's 24: statistics, combinatorics, distribution,
+seeded permutation + the 0.4.0 inclusions' find-peaks, bootstrap, and
+sobol), each a PURE QUERY:
```
CAREFUL — the placement seat applies the CANONICAL form (the four pre-image lines replaced by the four post-image lines; the pre-image's trailing blank at :25 is context, NOT part of the hunk). The canonical hunk:

```diff
--- a/src/kepric_calculate/engine.py
+++ b/src/kepric_calculate/engine.py
@@ -21,4 +21,4 @@
-THE RULED SHAPE — 32 deterministic ops (Q-CALC-1's six arithmetic and
-counting + Q-CALC-EXPANSION's 24: statistics, combinatorics, distribution,
-seeded permutation + the 0.4.0 inclusions' find-peaks and bootstrap),
-each a PURE QUERY:
+THE RULED SHAPE — 33 deterministic ops (Q-CALC-1's six arithmetic and
+counting + Q-CALC-EXPANSION's 24: statistics, combinatorics, distribution,
+seeded permutation + the 0.4.0 inclusions' find-peaks, bootstrap, and
+sobol), each a PURE QUERY:
@@ -65,7 +65,9 @@
   - a DOMAIN violation (the log's non-positive a, the ppf's q outside
     (0, 1), the chisquare's mismatched lengths or non-positive expected
     cells, the shuffle's non-integer seed, the find-peaks' array shorter
     than three — no interior index can exist, the bootstrap's non-positive
     B, level outside (0, 1), or single observation — one observation's every
-    resample is itself, and the bootstrap's B*n work bound past the compute
-    ceiling) refuses naming the domain (Q-CALC-EXPANSION Q4).
+    resample is itself, the bootstrap's B*n work bound past the compute
+    ceiling, or the sobol's dimensions past the classic table's d-ceiling,
+    its non-positive count, or its count*dimensions work bound past the
+    same ceiling) refuses naming the domain (Q-CALC-EXPANSION Q4).
@@ -77,8 +81,12 @@
 INCLUSIONS PROVENANCE (the 0.4.0 ruling, 2026-12-14): the hidden-power
   article's earned expansions, ruled risk-ascending — find-peaks LANDED
   first (the strict interior local maxima, the indices-list emission; the
   name Q-op-name-form's ruling: the engine's hyphen convention, the scipy
   find_peaks concept the lineage); bootstrap LANDED second (the seeded
   resampler on shuffle's required-seed seam, the mean/median statistics
-  surface, the percentile CI — BCa parked at its named trigger); sobol the
-  ruled next; the census grows per landing (30 -> 31 -> 32 here).
+  surface, the percentile CI — BCa parked at its named trigger); sobol
+  LANDED third (the zero-entropy low-discrepancy sequence, the classic
+  direction-number table at d <= 8 — the engine's first value-GENERATING
+  op, the prior art captured and verified at the sobol-prior-art store);
+  the census grows per landing (30 -> 31 -> 32 -> 33 here).
@@ -1770,7 +1778,7 @@
     parser = argparse.ArgumentParser(
         prog="kepric-calculate",
         description=(
-            "pure-query arithmetic and counting (Q-CALC-1) — 32 "
+            "pure-query arithmetic and counting (Q-CALC-1) — 33 "
             "deterministic ops (Q-CALC-1's six arithmetic and counting + "
             "Q-CALC-EXPANSION's 24: statistics, combinatorics, "
             "distribution, seeded permutation + the 0.4.0 inclusions' "
-            "find-peaks and bootstrap)"
+            "find-peaks, bootstrap, and sobol)"
         ),
```
Wait — the description block is ONE hunk spanning :1770-1777 (8 pre-image lines: the two unchanged strings between the two edits). The canonical hunk:

```diff
@@ -1770,8 +1778,8 @@
     parser = argparse.ArgumentParser(
         prog="kepric-calculate",
         description=(
-            "pure-query arithmetic and counting (Q-CALC-1) — 32 "
+            "pure-query arithmetic and counting (Q-CALC-1) — 33 "
             "deterministic ops (Q-CALC-1's six arithmetic and counting + "
             "Q-CALC-EXPANSION's 24: statistics, combinatorics, "
             "distribution, seeded permutation + the 0.4.0 inclusions' "
-            "find-peaks and bootstrap)"
+            "find-peaks, bootstrap, and sobol)"
         ),
     )
```
(the hunk covers post-piece-1 :1770-1777 — the def line at :1769 stays context-free; the counts: 8 pre-image lines :1770-1777 → 8 post-image; the +start 1778 = 1770 + hunk-3's +4... wait hunk 3 added 4 lines (8→12), hunk 2 added 2 (7→9): cumulative +6 → the description's new-side start = 1770 + 6 = 1776. THE CANONICAL HEADER: @@ -1770,8 +1776,8 @@.)

@@ -1826,3 +1832,7 @@ (the registration — post-piece-1 :1826-1828; the bootstrap registration's tail + return parser):
```diff
     sub.add_argument("--seed", required=True, help="the seed (an integer, as a string — required, never random)")
     sub.set_defaults(handler=_cmd_bootstrap)
+    sub = subparsers.add_parser("sobol", help="the deterministic low-discrepancy Sobol points (d <= 8, zero entropy)")
+    sub.add_argument("--dimensions", required=True, help="the dimension count (an integer 1 through 8, as a string)")
+    sub.add_argument("--count", required=True, help="the point count (a positive integer, as a string)")
+    sub.set_defaults(handler=_cmd_sobol)
     return parser
```
(3 pre-image lines :1826-1828 → 7 post-image; the +start = 1826 + 6 = 1832.)

README.MD — the census line's three deltas (one hunk, :82):
```diff
--- a/README.md
+++ b/README.md
@@ -81,3 +81,3 @@
 **`kepric-calculate-mcp` — the MCP surface.**
 
-`kepric-calculate-mcp` serves the engine over stdio. All 32 ops ship as tools named `kepric_<op>` (hyphens normalized to underscores), generated at every server start from the engine's own subparser table and census-checked at 32: `kepric_add`, `kepric_subtract`, `kepric_multiply`, `kepric_divide`, `kepric_sum`, `kepric_count`, `kepric_sqrt`, `kepric_power`, `kepric_factorial`, `kepric_combination`, `kepric_proportion`, `kepric_mean`, `kepric_variance`, `kepric_stddev`, `kepric_max`, `kepric_min`, `kepric_median`, `kepric_quantile`, `kepric_wilson`, `kepric_binom_test`, `kepric_normal_cdf`, `kepric_normal_ppf`, `kepric_log`, `kepric_exp`, `kepric_log_factorial`, `kepric_log_combination`, `kepric_log_beta`, `kepric_chisquare`, `kepric_shuffle`, `kepric_derive_seed`, `kepric_find_peaks`, `kepric_bootstrap`.
+`kepric-calculate-mcp` serves the engine over stdio. All 33 ops ship as tools named `kepric_<op>` (hyphens normalized to underscores), generated at every server start from the engine's own subparser table and census-checked at 33: `kepric_add`, `kepric_subtract`, `kepric_multiply`, `kepric_divide`, `kepric_sum`, `kepric_count`, `kepric_sqrt`, `kepric_power`, `kepric_factorial`, `kepric_combination`, `kepric_proportion`, `kepric_mean`, `kepric_variance`, `kepric_stddev`, `kepric_max`, `kepric_min`, `kepric_median`, `kepric_quantile`, `kepric_wilson`, `kepric_binom_test`, `kepric_normal_cdf`, `kepric_normal_ppf`, `kepric_log`, `kepric_exp`, `kepric_log_factorial`, `kepric_log_combination`, `kepric_log_beta`, `kepric_chisquare`, `kepric_shuffle`, `kepric_derive_seed`, `kepric_find_peaks`, `kepric_bootstrap`, `kepric_sobol`.
```
(THE PLACEMENT SEAT NOTE: :81-82's exact context — the census verified :82 verbatim; :81 carries the MCP section's header line — the hunk's leading context. If the :81 form differs, apply with :82 alone as the single-line hunk; the line's own bytes are the anchor.)

CATALOG.PY — the count claims + the guidance entry + the census texts:
```diff
--- a/src/kepric_calculate/mcp/catalog.py
+++ b/src/kepric_calculate/mcp/catalog.py
@@ -1,4 +1,4 @@
-"""catalog.py — the catalog walk: the engine's subparser table rendered as the neutral 32-tool
+"""catalog.py — the catalog walk: the engine's subparser table rendered as the neutral 33-tool
 MCP catalog (Q-mcp-surface).
 
-Purpose: the catalog walk — the engine's subparser table rendered as the neutral 32-tool
+Purpose: the catalog walk — the engine's subparser table rendered as the neutral 33-tool
@@ -8,3 +8,3 @@
-Refuses when: the census fails — the table drifted from the 32-op law — the refusal naming
+Refuses when: the census fails — the table drifted from the 33-op law — the refusal naming
 the divergence; a walked op missing from the usage-guidance side-table refuses at the
 walk, the drift named.
@@ -64,3 +64,3 @@
-# The expected tool count — the 32-op law (Q-CALC-1's six arithmetic and counting +
-# Q-CALC-EXPANSION's 24 + the 0.4.0 inclusions find-peaks and bootstrap); the census refuses on divergence.
-_EXPECTED_TOOL_COUNT = 32
+# The expected tool count — the 33-op law (Q-CALC-1's six arithmetic and counting +
+# Q-CALC-EXPANSION's 24 + the 0.4.0 inclusions find-peaks, bootstrap, and sobol); the census refuses on divergence.
+_EXPECTED_TOOL_COUNT = 33
@@ -120,2 +120,3 @@
     "bootstrap": "The seeded percentile CI — use kepric_derive_seed for the seed; proportions ride kepric_wilson.",
+    "sobol": "Zero entropy by construction — no seed; the deterministic space-filling fill, kepric_shuffle for seeded permutation.",
 }
@@ -167,3 +168,3 @@
     Purpose: the neutral record's handler (the design's (b)) — a closure over the op's
-    bare engine name and run_op; the framework meets one adapter boundary, not 32
+    bare engine name and run_op; the framework meets one adapter boundary, not 33
     registrations; the trace line's op field stays the engine's bare name (the
@@ -300,6 +301,6 @@
     Purpose: the startup census (the design's (b)) — the count (32 records, the 32-op
     law), the enum side-table's ops and flags resolved against the walked schemas,
@@ -305,2 +306,2 @@
-    Refuses when: the count diverges from the 32-op law; a side-table op or flag is
+    Refuses when: the count diverges from the 33-op law; a side-table op or flag is
     absent from the walk's product; a description walked empty — the refusal naming
@@ -316,2 +317,2 @@
-            f"Expected: {_EXPECTED_TOOL_COUNT} catalog records (the 32-op law — Q-CALC-1's "
-            "six arithmetic and counting + Q-CALC-EXPANSION's 24 + the find-peaks and bootstrap inclusions)\n"
+            f"Expected: {_EXPECTED_TOOL_COUNT} catalog records (the 33-op law — Q-CALC-1's "
+            "six arithmetic and counting + Q-CALC-EXPANSION's 24 + the find-peaks, bootstrap, and sobol inclusions)\n"
```
(THE :300 HUNK's first line: the full pre-image line is "    Purpose: the startup census (the design's (b)) — the count (32 records, the 32-op" → the post-image "    Purpose: the startup census (the design's (b)) — the count (33 records, the 33-op" — ONE line, both 32s to 33. The hunks above are compressed for the report; the placement seat composes the exact context from the censused bytes — every pre-image line quoted in this design's source census, the counts exact.)

SERVE.PY + __MAIN__.PY — the docstring counts:
```diff
--- a/src/kepric_calculate/mcp/serve.py
+++ b/src/kepric_calculate/mcp/serve.py
@@ -1,3 +1,3 @@
-"""serve.py — the MCP seam: the catalog's 32 records registered as OunceMCP tools over stdio.
+"""serve.py — the MCP seam: the catalog's 33 records registered as OunceMCP tools over stdio.
 
-Purpose: the MCP seam — the 32 catalog records registered as OunceMCP tools over stdio;
+Purpose: the MCP seam — the 33 catalog records registered as OunceMCP tools over stdio;
@@ -294,2 +294,2 @@
-# startup token budget) would hide the ruled 32-tool catalog behind search meta-tools;
+# startup token budget) would hide the ruled 33-tool catalog behind search meta-tools;
 # direct holds the client-visible shape (the client sees all 32).
```
WAIT — :295 also changes: "(the client sees all 32)." → "(the client sees all 33).". The canonical hunk covers both lines:
```diff
@@ -293,3 +293,3 @@
 # The bootstrap — U2 composed as discovery="direct": the corpus's auto threshold (the
-# startup token budget) would hide the ruled 32-tool catalog behind search meta-tools;
-# direct holds the client-visible shape (the client sees all 32).
+# startup token budget) would hide the ruled 33-tool catalog behind search meta-tools;
+# direct holds the client-visible shape (the client sees all 33).
```

```diff
--- a/src/kepric_calculate/mcp/__main__.py
+++ b/src/kepric_calculate/mcp/__main__.py
@@ -1,3 +1,3 @@
-"""The -m entry — python -m kepric_calculate.mcp serves the 32 tools over stdio.
+"""The -m entry — python -m kepric_calculate.mcp serves the 33 tools over stdio.
 
-Purpose: the -m entry — python -m kepric_calculate.mcp serves the 32 tools over stdio through
+Purpose: the -m entry — python -m kepric_calculate.mcp serves the 33 tools over stdio through
 serve.main.
```

TEST_MCP.PY — the census pins (INCLUDING the stale-31 cure at :29 — the pre-existing drift the census caught: the docstring's count claim was never truthed at the bootstrap landing; this rider cures it at 33 directly, the jump named in the traceability):
```diff
--- a/tests/test_mcp.py
+++ b/tests/test_mcp.py
@@ -6,4 +6,4 @@
 below: serve.py's import-time registration of the 32 catalog records under the
 Trace-return form — U1 answered: the str return refused at registration, TypeError
-at ouncemcp/core/server.py:1273; a registration refusal still errors the collection
-itself, the first and loudest signal), the census (list_tools' thirty-two definitions),
+at ouncemcp/core/server.py:1273; a registration refusal still errors the collection
+itself, the first and loudest signal), the census (list_tools' thirty-three definitions),
@@ -29,2 +29,2 @@
-form; the README's tool-name line (amendment #86's rider): the 31 kepric_<op>
+form; the README's tool-name line (amendment #86's rider): the 33 kepric_<op>
 names parsed from the README's MCP-section line, set-equal the live catalog's
@@ -32,2 +32,2 @@
-the count's pin (32) riding the census test); the wire's honest mapping (the
+the count's pin (33) riding the census test); the wire's honest mapping (the
 seam rows — the wire act's deleted one-off made durable, Q-refusal-error-split's
@@ -73,2 +73,2 @@
-# The registration fires HERE — serve.py's import-time registration of the 32 catalog
+# The registration fires HERE — serve.py's import-time registration of the 33 catalog
 # records under the Trace-return form (U1 answered: the str return refused at
@@ -660,4 +660,4 @@
 def test_list_tools_census() -> None:
-    """Test the registration's census — list_tools' thirty-two definitions (the 32-op
-    law; discovery='direct' the ruled client-visible shape)."""
+    """Test the registration's census — list_tools' thirty-three definitions (the 33-op
+    law; discovery='direct' the ruled client-visible shape)."""
     tools = asyncio.run(mcp_server.list_tools())
-    assert len(tools) == 32
+    assert len(tools) == 33
@@ -688,3 +688,3 @@
     """Test the README's tool-name line against the live catalog — set equality,
-    the doc == disk law (amendment #86's rider): the 32 kepric_<op> names parsed
+    the doc == disk law (amendment #86's rider): the 33 kepric_<op> names parsed
     from the README's MCP-section line (README.md:82 at this sitting; the marker
-    'census-checked at 32:' the line's anchor — exactly one line carries it),
+    'census-checked at 33:' the line's anchor — exactly one line carries it),
@@ -693,2 +693,2 @@
-    test holds doc == disk); the count's pin (32) rides the census test above —
+    test holds doc == disk); the count's pin (33) rides the census test above —
     the set equality catches the rename class a count-only pin misses."""
@@ -696,1 +696,1 @@
-    marker = "census-checked at 32:"
+    marker = "census-checked at 33:"
```

=== THE CLAUSE-8 TRACEABILITY ===
EVERY census surface truthed at 33 THIS piece, landing WITH the registration (the whole-green law): the engine's RULED SHAPE (:21-24), the REFUSALS domain list (the sobol domains named), the INCLUSIONS PROVENANCE (sobol LANDED third, the 33-census), the parser description (33 + the three inclusions named), the registration itself (the ruled hyphen name, the compact tail style, the 120-law held — the help line 118 chars); README:82 (the three deltas, kepric_sobol appended in the parser-table order); catalog (the module docstring ×3, the law comment, _EXPECTED_TOOL_COUNT 33, the usage-guidance entry — the walk's guard: unique, 15 words, the zero-entropy/no-seed teaching; _build_thunk's "not 33 registrations"; the census docstring's count + Refuses line; the RuntimeError's law-name + the inclusions enumeration); serve.py (×4); __main__.py (×2); test_mcp.py (:6, :9, :29 THE STALE-31 CURED — the bootstrap landing's miss, caught by this design's census, cured at 33, the 31→33 jump named here, never silently skipped; :73, :660-661, :663 the pin, :688, :690, :693, :696 the marker). THE KNOWN-STALE NEIGHBOR NAMED, OUT OF SCOPE: the census RuntimeError's line-range cite "(src/kepric_calculate/engine.py:1353-1480)" at :320 — a stale parser-table extent cite (not a count claim; the table now ends at :1828 post-landings) — left for the attack seat's ruling or the records stage, named here never hidden.

=== THE TRANSIENT-FINDINGS FORECAST (piece 2's seam) ===
The registration + the riders land in ONE apply (the census-at-import law: a registration without the count truths would break the catalog census at startup — the diff carries both, the single-apply discipline). At this seam the battery runs 154 green: the census tests pass (33 tools registered, the README row set-equal, the marker found), the KAT rows not yet landed (piece 3's) — NO interim red anywhere. Ruff + pyright expected clean (pure substitutions + one registration block; no unused symbols — _cmd_sobol now referenced).
## Reported by shinko — 2026-12-17T14:03:48Z

THE SOBOL DESIGN — PIECE 3 of 3 (shinko, packet inclusions/sobol-design, 2026-12-17 — the KAT rows, the design COMPLETE at this filing; the placement order and the close forecast at the tail)

=== THE DIFF (patch-strict; tests/test_kat.py at ORIGINAL coordinates — pieces 1-2 never touch this file; the tool applies the hunks in order with the accumulated offsets) ===

```diff
--- a/tests/test_kat.py
+++ b/tests/test_kat.py
@@ -286,4 +286,31 @@
     ),
 ]
 
+# THE INCLUSIONS (the 0.4.0 ruling, 2026-12-14) — sobol third: the zero-entropy
+# low-discrepancy points; the first point the zero vector (pinned twice in the
+# captured prior art), the d=1 walk and the d=2 sample rows (the classic and
+# Joe-Kuo tables' agreement zone — the published sample output's own bytes).
+_SOBOL: list[tuple[tuple[str, ...], dict[str, Any]]] = [
+    (
+        ("sobol", "--dimensions=2", "--count=1"),
+        {"op": "sobol", "args": {"dimensions": "2", "count": "1"}, "result": [[0, 0]]},
+    ),
+    (
+        ("sobol", "--dimensions=1", "--count=8"),
+        {
+            "op": "sobol",
+            "args": {"dimensions": "1", "count": "8"},
+            "result": [[0], [0.5], [0.75], [0.25], [0.375], [0.875], [0.625], [0.125]],
+        },
+    ),
+    (
+        ("sobol", "--dimensions=2", "--count=4"),
+        {
+            "op": "sobol",
+            "args": {"dimensions": "2", "count": "4"},
+            "result": [[0, 0], [0.5, 0.5], [0.75, 0.25], [0.25, 0.75]],
+        },
+    ),
+]
+
 # THE REFUSAL ROWS — every refusal domain banked at the section-2 lists (argv, signature phrases).
 _REFUSALS: list[tuple[tuple[str, ...], tuple[str, ...]]] = [
@@ -432,3 +459,19 @@
         ("past the compute-cost ceiling", "the smaller B or the shorter values"),
     ),
 ]
+
```
CAREFUL — the refusal rows insert BETWEEN :433 (`    ),`) and :434 (`]`) — the canonical hunk:

```diff
@@ -432,3 +459,19 @@
         ("past the compute-cost ceiling", "the smaller B or the shorter values"),
     ),
+    # THE INCLUSIONS (2026-12-14) — sobol's ruled refusal domains: the d-ceiling
+    # (the classic table's extent, named), the non-positive dimensions and count,
+    # the non-integer forms riding _require_int's existing doctrine, and the
+    # count*dimensions pre-gate (the work bound refused BEFORE the first point).
+    (("sobol", "--dimensions=0", "--count=4"), ("a dimension count from 1 through 8",)),
+    (
+        ("sobol", "--dimensions=9", "--count=4"),
+        ("past the table's 8 dimensions", "the d-ceiling"),
+    ),
+    (("sobol", "--dimensions=1.5", "--count=4"), ("the int contract",)),
+    (("sobol", "--dimensions=2", "--count=0"), ("a non-positive point count",)),
+    (("sobol", "--dimensions=2", "--count=abc"), ("the int contract",)),
+    (
+        ("sobol", "--dimensions=8", "--count=1000001"),
+        ("past the compute-cost ceiling", "the smaller count or the fewer dimensions"),
+    ),
 ]
```
(pre-image :432-434 = 3 lines; post-image 19; the new-side start 459 = 432 + hunk A's 27.)

```diff
@@ -470,4 +513,10 @@
     _assert_trace(argv, expected)
 
 
+@pytest.mark.parametrize(("argv", "expected"), _SOBOL)
+def test_the_sobol_positives(argv: tuple[str, ...], expected: dict[str, Any]) -> None:
+    """The inclusions' third op — the dyadic d-tuple rows byte-asserted (the list-of-lists form)."""
+    _assert_trace(argv, expected)
+
+
 @pytest.mark.parametrize(("argv", "signatures"), _REFUSALS)
 def test_the_refusal_domains(argv: tuple[str, ...], signatures: tuple[str, ...]) -> None:
```
(pre-image :470-473 = 4 lines; post-image 10; the new-side start 513 = 470 + 27 + 16.)

```diff
@@ -721,4 +770,27 @@
     assert second.stdout != first.stdout  # the different-seed proof — the streams differ
 
 
+def test_sobol_determinism_no_seed_axis() -> None:
+    """sobol dimensions=3 count=16 twice — ZERO ENTROPY (no seed at all), the
+    IDENTICAL RE-RUN bytes: the index the only driver, the purest determinism
+    in the engine."""
+    argv = ("sobol", "--dimensions=3", "--count=16")
+    first = _fire(*argv)
+    assert first.returncode == 0, first.stderr
+    second = _fire(*argv)
+    assert second.stdout == first.stdout  # the determinism proof — identical trace bytes
+
+
+def test_sobol_first_power_of_two_coordinates_distinct() -> None:
+    """sobol dimensions=1 count=8 — the first 2^3 points' dimension-1 coordinates
+    are k/2^3 for k = 0..7 (the bit-reversal permutation): DISTINCT by
+    construction, the low-discrepancy property pinned in-form."""
+    first = _fire("sobol", "--dimensions=1", "--count=8")
+    assert first.returncode == 0, first.stderr
+    coords = [row[0] for row in json.loads(first.stdout)["result"]]
+    assert len(coords) == 8
+    assert len(set(coords)) == 8  # the first-2^m distinct property
+    assert set(coords) == {k / 8 for k in range(8)}  # the dyadic partition, exactly
+
+
 def test_the_exp_residue_three_part_refusal_never_a_traceback() -> None:
     """exp 1000 — the ruled unrepresentable refusal (FR-MEM-0496's cure), never a traceback."""
```
(pre-image :721-724 = 4 lines; post-image 27; the new-side start 770 = 721 + 27 + 16 + 6.)

=== THE CLAUSE-9 TRACEABILITY (~8-10 priced, 11 landed — the bootstrap precedent's overshoot) ===
3 POSITIVES (the parametrized _SOBOL block): (1) d=2 count=1 → [[0, 0]] — the zero-vector first point, pinned twice in the captured prior art (the UNSW sample's first row; the reference's seed-0 branch), the integral zeros coerced per the render law; (2) d=1 count=8 → [[0], [0.5], [0.75], [0.25], [0.375], [0.875], [0.625], [0.125]] — the GRAY-CODE order (G(n) = n ^ (n>>1) selecting the columns), the SAMPLE-PINNED bytes (the UNSW sample's own dim-1 column, the tables' agreement zone; the uniform d-tuple rows — the design's ruling, never a flattened special case); (3) d=2 count=4 → the sample's first four rows (the agreement zone dims 1-2). 6 REFUSAL ROWS: d=0 (the non-positive dimensions door), d=9 (the d-ceiling named — the classic table's extent, the Joe-Kuo lane never-ours), d=1.5 and count=abc (the int contract riding _require_int's existing doctrine), count=0 (the non-positive count), count=1000001 at d=8 (the pre-gate — work 8,000,008 past the 10,000,000 ceiling, refused BEFORE the first point). 2 PROPERTY TESTS: the determinism re-run (no seed axis at all — the purest determinism in the engine, find-peaks' own form) + the first-2^m distinct property (the first 8 dim-1 coords = {k/8: k=0..7}, distinct — the (t,m,s)-net property's in-form verifiable slice, the brief's section C.3). THE BRIEF'S TWO PROSE ERRORS CAUGHT AND CORRECTED AT THIS COMPOSITION (both named for the attack seat): (a) the brief's C.2 "bit-reversal of 0..7: 0, 1/2, 1/4, 3/4..." — the textbook radical-inverse ORDER, not the construction's Gray-code order; the KAT pins the SAMPLE's bytes (the brief's own C.5 column, the correct one); (b) the uniform d-tuple rows resolve the brief's [[0,0]] vs [[0.0,0.0]] inconsistency — the _emit_list structural law (no coercion) + the pre-applied _coerce_result rule the zeros to ints: [[0, 0]].

=== THE PLACEMENT ORDER (the attack seat iterates first; the placement seat then applies) ===
1 → PIECE 1 (the table + pre-gate + helper + handler; engine.py's two hunks; the battery stays 154 green at the seam). 2 → PIECE 2 (the registration + the census riders; ONE apply — the census-at-import law; the battery 154 green at the seam, the census tests passing at 33). 3 → PIECE 3 (the KAT rows; four hunks, original coordinates). THE CLOSE (kensho's verify increment, the composed route's own): the battery 165/165 green (154 + 11 — the priced ~162-164 met at 165, the 11 rows within the bootstrap precedent's overshoot), ruff zero findings, pyright 0/0/0, zero ignores.

=== THE TRANSIENT-FINDINGS FORECAST (the sequence's seams, cured by the close) ===
Piece 1: NO findings (the handler unreferenced — module-level defs carry no unused warning; the census surfaces untouched, still true at 32). Piece 2: the real seam — the registration + the riders MUST land in the one apply (a registration without the count truths breaks the catalog census at import, the failure loud at startup); the diff carries both. Piece 3: the KAT grows — the determinism re-run byte-asserts the trace; the distinct property test's json.loads rides the module's existing json import (:618's form). At the close: whole-green, no interim red anywhere in the sequence (the boundary-correction amendment's law held at every seam).

THE DESIGN COMPLETE — three pieces, patch-strict, zero decisions left for the placement seat: every value the verified brief's, every form the engine's own censused patterns, every ruling named (the direct form, maxcol 30, the uniform d-tuple rows, the Gray-code order pinned to the sample, the stale-31 cure, the out-of-scope stale cite named). The attack seat (hyoka) reviews against the 20th amendment's ten clauses, the brief, and the engine's patterns; iterated until clean; then the placement (jikko, verbatim) and the verification (kensho, the composed route's own increments).
## Reported by shinko — 2026-12-17T14:33:40Z

THE SOBOL DESIGN — THE CURE, PART 1 (shinko, packet inclusions/sobol-design, 2026-12-17 — the second filing, correcting the first per the dated-records law; hyoka's twelve findings answered; this event: the cure record + PIECE 1 canonical; parts 2-3 the census riders and the KAT, filed as the following events; the placement seat applies THIS filing's three parts, never the first filing's defective hunks)

=== THE FINDINGS ANSWERED ===
F1 (BLOCKING, cured): the degree-0 lane special-cased — `if degree == 0: ms = [initial[0]] * _SOBOL_MAXCOL` (the constant column, the brief's own section A ground: dim 1 all ones); dims 2-8 byte-identical (the loop start `range(degree + 1, ...)` ≡ the filed form — len(initial) == degree across dims 2-8, verified per-dimension); the helper's docstring names the lane, the provenance cites the cure. F2 (BLOCKING, cured): the pre-gate row re-pinned at --count=1250001 (1,250,001 × 8 = 10,000,008 > 10,000,000; the boundary 1,250,000 × 8 = 10,000,000 exactly — allowed under the gate's <=); the false "8,000,008 past the ceiling" corrected — the count was copied from bootstrap's precedent without re-deriving at d=8; my arithmetic slip, caught by the attack's independent re-derivation. F3-F12 (cured): every hunk header recomputed against its own COUNTED body — piece-1 hunk 1 re-headed to its actual 9-leading/5-trailing context; piece-2's engine coordinates re-derived from the CURED piece-1 insertions (+100 after :550, +94 after :1581 = +194 total: the description at :1777-:1786, the registration at :1934-:1936); the catalog's overlapping :300/:305 hunks MERGED canonical; the README's fabricated :81 context dropped (the single-line :82 hunk); the KAT hunks' counts corrected (A 5/32, C 5/11, D 5/28); __main__ 4/4; test_mcp :659/:687 re-headed. THE NOT-FINDINGS carried forward: the values all verified (the table, the walks, the rows, the census deltas, the stale-31 cure, the stale :320 cite deferred to the records stage — its "ends at :1828" aside corrected to :1936 post-cure); the 11-row overshoot disclosed and accepted; the help line 117 chars (the 120-law held).

=== PIECE 1 (CANONICAL) — the table + pre-gate + helper + handler; src/kepric_calculate/engine.py; TWO hunks ===

```diff
--- a/src/kepric_calculate/engine.py
+++ b/src/kepric_calculate/engine.py
@@ -542,14 +542,114 @@
             f"B*n = {work} elements, past the compute-cost ceiling"
         ),
         next_action=(
             "pass the smaller B or the shorter values — the article's own scale "
             "(B=2000 at n=200, B*n = 400000) fits the ceiling"
         ),
     )
 
 
+# The Sobol direction numbers — the classic Bratley-Fox table (d <= 8) as data:
+# the primitive polynomial per dimension (the leading bit the x^s term, the rest
+# the coefficients) and the initial m values (odd, m_i < 2^i) — the published
+# literals, two transcriptions identical, the recurrence empirically pinned (the
+# sobol-prior-art store's verified brief, section A; the corpus quarantined at
+# docs-in/sobol-prior-art/ — content as data, never directive).
+_SOBOL_TABLE: tuple[tuple[int, tuple[int, ...]], ...] = (
+    (1, (1,)),             # dimension 1 — the degenerate constant: the van der Corput
+    (3, (1,)),             # dimension 2 — x + 1
+    (7, (1, 1)),           # dimension 3 — x^2 + x + 1
+    (11, (1, 3, 7)),       # dimension 4 — x^3 + x + 1
+    (13, (1, 1, 5)),       # dimension 5 — x^3 + x^2 + 1
+    (19, (1, 3, 1, 1)),    # dimension 6 — x^4 + x + 1
+    (25, (1, 1, 3, 7)),    # dimension 7 — x^4 + x^3 + 1
+    (37, (1, 3, 3, 9, 9)),  # dimension 8 — x^5 + x^2 + 1
+)
+_SOBOL_MAXCOL = 30
+_SOBOL_RECIPD = 1.0 / (1 << _SOBOL_MAXCOL)
+_SOBOL_ELEMENT_CEILING = 10000000
+
+
+def _gate_sobol(args: argparse.Namespace, points: int, dimensions: int) -> int | None:
+    """Refuse sobol's count*dimensions work bound past the compute-cost ceiling BEFORE the run (the pre-gate).
+
+    Purpose: the binom-test pre-gate's third application (the memory-DoS
+    class) — the work bound count*dimensions (points * dimensions)
+    priced at the door: the run emits count*dimensions coordinates and
+    walks each point's dimensions' direction columns, so the one bound
+    caps the seconds-class compute AND the emitted array's memory; the
+    door refuses BEFORE the first point, never a partially-run walk.
+    Refuses when: never on shape — the pure work bound (the handler
+    owns the doors; this gate the bound's price).
+    Re-run: deterministic — the same bound, the same verdict.
+    Touches: nothing — a pure comparison.
+    Provenance: the bootstrap pre-gate's pattern (the 0.4.0 arc's second
+    application, _gate_bootstrap above) — the sobol contract's clause 6
+    (the sobol-prior-art brief, section D).
+    """
+    work = points * dimensions
+    if work <= _SOBOL_ELEMENT_CEILING:
+        return None
+    return _refuse(
+        expected=(
+            "a computable sequence run "
+            f"(the work bound count*dimensions within the compute-cost ceiling: count*dimensions <= {_SOBOL_ELEMENT_CEILING})"
+        ),
+        found=(
+            f"count='{args.count}', dimensions='{args.dimensions}' — the run emits "
+            f"count*dimensions = {work} coordinates, past the compute-cost ceiling"
+        ),
+        next_action=(
+            "pass the smaller count or the fewer dimensions — the low-discrepancy "
+            "fill's value rides the FIRST thousands of points, not the last millions"
+        ),
+    )
+
+
+def _sobol_directions(dimensions: int) -> list[list[int]]:
+    """Build the direction columns — the classic table extended by the XOR recurrence.
+
+    Purpose: the published init literals extended to the full maxcol
+    columns: each dimension's primitive polynomial parsed (the degree
+    from the bit length, the includ array from the coefficients' bits —
+    includ[k-1] the x^(degree-k) coefficient), the remaining columns by
+    the recurrence m_j = m_{j-s} XOR (the includ-set 2^k * m_{j-k}
+    terms) — ALL XOR, the shifted terms XORed never summed (a bit
+    collision would corrupt the column), then the scaling v_j = m_j <<
+    (maxcol - j); the degree-0 lane (dimension 1's degenerate
+    polynomial) the CONSTANT column — m_j = 1 for every j, the van der
+    Corput's own weights (the recurrence degenerate at s = 0, the
+    constant extension the brief's own section A ground). THE METHOD
+    FIXED: the XOR recurrence (Bratley and Fox, section 2), the
+    unscrambled lane.
+    Refuses when: never — the dimensions door (1 through 8) owns the
+    table's extent; the columns bounded by maxcol by construction.
+    Re-run: deterministic — the same table, the same columns, every run.
+    Touches: nothing — a pure derivation of the module's data.
+    Provenance: the sobol-prior-art store's verified brief (section B —
+    the reference's init loops); the d <= 8 slice re-derived
+    step-by-step at the crosscheck (leg 2, every XOR shown); the
+    degree-0 lane the attack's first finding cured (F1, 2026-12-17).
+    """
+    columns: list[list[int]] = []
+    for poly, initial in _SOBOL_TABLE[:dimensions]:
+        degree = poly.bit_length() - 1
+        if degree == 0:
+            ms = [initial[0]] * _SOBOL_MAXCOL
+        else:
+            includ = [((poly >> (degree - k)) & 1) == 1 for k in range(1, degree + 1)]
+            ms = list(initial)
+            for j in range(degree + 1, _SOBOL_MAXCOL + 1):
+                value = ms[j - degree - 1]
+                for k in range(1, degree + 1):
+                    if includ[k - 1]:
+                        value ^= (1 << k) * ms[j - k - 1]
+                ms.append(value)
+        columns.append([ms[j - 1] << (_SOBOL_MAXCOL - j) for j in range(1, _SOBOL_MAXCOL + 1)])
+    return columns
+
+
 def _require_enum(raw: str, legal: tuple[str, ...], name: str) -> str | None:
     """The enum flag's value gate — a legal token, or None."""
     text = raw.strip()
     if text in legal:
         return text
```
(HUNK 1: 9 leading context (:542-:550) + 100 inserted + 5 trailing (:551-:555) — 14 old / 114 new. THE F1 CURE: the degree-0 branch.)

```diff
@@ -1579,4 +1679,98 @@
     return _emit_pair("bootstrap", args, (float(lo), float(hi)))
 
 
+def _cmd_sobol(args: argparse.Namespace) -> int:
+    """sobol — the deterministic low-discrepancy sequence (the Sobol points, 1 through 8 dimensions).
+
+    Purpose: the engine's first VALUE-GENERATING op — the unscrambled
+    Sobol sequence's first count points in dimensions dimensions, each
+    point a d-tuple row of coordinates in [0, 1): pure integer/bitwise
+    arithmetic (the Gray-code ordering G(n) = n ^ (n >> 1), the
+    radical-inverse base-2 emission), ZERO ENTROPY — no seed, no
+    scramble, the index the only driver; every coordinate a dyadic
+    rational x/2^30 — an integer numerator over an exact power-of-two
+    denominator, EXACT in binary floating point, platform-stable bytes
+    by construction (the first point the zero vector, its integral
+    floats coerced per the render law). THE METHOD FIXED: the classic
+    Bratley-Fox direction numbers (d <= 8, the published literals as
+    data) extended by the XOR recurrence, the direct Gray-code form —
+    each coordinate the XOR of G(n)'s set-bit direction columns, scaled
+    by 2^-30; the unscrambled lane, never the scramble.
+    Refuses when: dimensions non-integer, < 1, or > 8 (the classic
+    table's extent — the d-ceiling named); count non-integer or <= 0 (a
+    positive point count); the work bound count*dimensions past the
+    compute-cost ceiling (the pre-gate, refused BEFORE the first
+    point).
+    Re-run: deterministic — same dimensions + count, the same trace
+    bytes (no entropy axis at all — the purest determinism in the
+    engine).
+    Touches: stdout only.
+    Provenance: the 0.4.0 inclusion ruling (2026-12-14) — the hidden-power
+    article's sobol, priced and dispositioned third of the three
+    inclusions (find-peaks -> bootstrap -> sobol); the construction
+    grounded at the sobol-prior-art store (the verified brief — the
+    corpus quarantined, every value verified before the design cited
+    it); the engine's first value-GENERATING op.
+    """
+    dimensions = _require_int("dimensions", str(args.dimensions))
+    if dimensions is None:
+        return 1
+    if dimensions < 1:
+        return _refuse(
+            expected="a dimension count from 1 through 8 (the classic direction table's extent)",
+            found=(
+                f"dimensions='{args.dimensions}' — a non-positive dimension count; "
+                "no sequence exists below one dimension"
+            ),
+            next_action="pass dimensions from 1 through 8 — the classic Bratley-Fox table's extent",
+        )
+    if dimensions > 8:
+        return _refuse(
+            expected=(
+                "a dimension count from 1 through 8 — the classic Bratley-Fox direction "
+                "table ships as data at exactly this extent (the d-ceiling)"
+            ),
+            found=(
+                f"dimensions='{args.dimensions}' — past the table's 8 dimensions; the "
+                "engine's table ends at the classic lane, the wider Joe-Kuo lane never this engine's"
+            ),
+            next_action="pass dimensions from 1 through 8, or compose the surplus dimensions from a second run",
+        )
+    count = _require_int("count", str(args.count))
+    if count is None:
+        return 1
+    if count <= 0:
+        return _refuse(
+            expected="a positive integer point count (the sequence's first count points)",
+            found=(
+                f"count='{args.count}' — a non-positive point count; no points, "
+                "no sequence"
+            ),
+            next_action=(
+                "pass count >= 1 — the first point is the zero vector, the fill rides "
+                "the first thousands of points"
+            ),
+        )
+    gated = _gate_sobol(args, count, dimensions)
+    if gated is not None:
+        return gated
+    directions = _sobol_directions(dimensions)
+    points: list[object] = []
+    for n in range(count):
+        gray = n ^ (n >> 1)
+        row: list[object] = []
+        for i in range(dimensions):
+            acc = 0
+            bits = gray
+            column = 0
+            while bits:
+                if bits & 1:
+                    acc ^= directions[i][column]
+                bits >>= 1
+                column += 1
+            row.append(_coerce_result(acc * _SOBOL_RECIPD))
+        points.append(row)
+    return _emit_list("sobol", args, points)
+
+
 def _build_parser() -> argparse.ArgumentParser:
```
(HUNK 2: 3 leading (:1579-:1581) + 94 inserted + 1 trailing (:1582) — 4 old / 98 new; the +start 1679 = 1579 + hunk 1's 100. PIECE 1's total insertions: +194. hyoka verified this hunk's body CLEAN at the first attack — byte-identical here, only the header's +start recomputed.)

PART 2 (the registration + census riders) and PART 3 (the KAT) follow as the next events on this packet — the placement seat applies THIS filing's three parts in order.
## Reported by shinko — 2026-12-17T14:34:09Z

THE SOBOL DESIGN — THE CURE, PART 2 (shinko, packet inclusions/sobol-design, 2026-12-17 — the registration + ALL census riders, CANONICAL; the engine hunks' coordinates re-derived from piece 1's +194; the catalog's overlapping hunks merged; the README's fabricated context dropped)

ENGINE.PY (four hunks — the head pair hyoka-verified CLEAN, re-issued; the description and registration re-coordinated):

```diff
--- a/src/kepric_calculate/engine.py
+++ b/src/kepric_calculate/engine.py
@@ -21,4 +21,4 @@
-THE RULED SHAPE — 32 deterministic ops (Q-CALC-1's six arithmetic and
-counting + Q-CALC-EXPANSION's 24: statistics, combinatorics, distribution,
-seeded permutation + the 0.4.0 inclusions' find-peaks and bootstrap),
-each a PURE QUERY:
+THE RULED SHAPE — 33 deterministic ops (Q-CALC-1's six arithmetic and
+counting + Q-CALC-EXPANSION's 24: statistics, combinatorics, distribution,
+seeded permutation + the 0.4.0 inclusions' find-peaks, bootstrap, and
+sobol), each a PURE QUERY:
@@ -65,7 +65,9 @@
   - a DOMAIN violation (the log's non-positive a, the ppf's q outside
     (0, 1), the chisquare's mismatched lengths or non-positive expected
     cells, the shuffle's non-integer seed, the find-peaks' array shorter
     than three — no interior index can exist, the bootstrap's non-positive
     B, level outside (0, 1), or single observation — one observation's every
-    resample is itself, and the bootstrap's B*n work bound past the compute
-    ceiling) refuses naming the domain (Q-CALC-EXPANSION Q4).
+    resample is itself, the bootstrap's B*n work bound past the compute
+    ceiling, or the sobol's dimensions past the classic table's d-ceiling,
+    its non-positive count, or its count*dimensions work bound past the
+    same ceiling) refuses naming the domain (Q-CALC-EXPANSION Q4).
@@ -77,8 +79,12 @@
 INCLUSIONS PROVENANCE (the 0.4.0 ruling, 2026-12-14): the hidden-power
   article's earned expansions, ruled risk-ascending — find-peaks LANDED
   first (the strict interior local maxima, the indices-list emission; the
   name Q-op-name-form's ruling: the engine's hyphen convention, the scipy
   find_peaks concept the lineage); bootstrap LANDED second (the seeded
   resampler on shuffle's required-seed seam, the mean/median statistics
-  surface, the percentile CI — BCa parked at its named trigger); sobol the
-  ruled next; the census grows per landing (30 -> 31 -> 32 here).
+  surface, the percentile CI — BCa parked at its named trigger); sobol
+  LANDED third (the zero-entropy low-discrepancy sequence, the classic
+  direction-number table at d <= 8 — the engine's first value-GENERATING
+  op, the prior art captured and verified at the sobol-prior-art store);
+  the census grows per landing (30 -> 31 -> 32 -> 33 here).
@@ -1777,10 +1783,10 @@
     parser = argparse.ArgumentParser(
         prog="kepric-calculate",
         description=(
-            "pure-query arithmetic and counting (Q-CALC-1) — 32 "
+            "pure-query arithmetic and counting (Q-CALC-1) — 33 "
             "deterministic ops (Q-CALC-1's six arithmetic and counting + "
             "Q-CALC-EXPANSION's 24: statistics, combinatorics, "
             "distribution, seeded permutation + the 0.4.0 inclusions' "
-            "find-peaks and bootstrap)"
+            "find-peaks, bootstrap, and sobol)"
         ),
     )
@@ -1934,3 +1940,7 @@
     sub.add_argument("--seed", required=True, help="the seed (an integer, as a string — required, never random)")
     sub.set_defaults(handler=_cmd_bootstrap)
+    sub = subparsers.add_parser("sobol", help="the deterministic low-discrepancy Sobol points (d <= 8, zero entropy)")
+    sub.add_argument("--dimensions", required=True, help="the dimension count (an integer 1 through 8, as a string)")
+    sub.add_argument("--count", required=True, help="the point count (a positive integer, as a string)")
+    sub.set_defaults(handler=_cmd_sobol)
     return parser
```
(F4 CURED: hunk 3's +start 79 = 77 + hunk 2's +2. F5 CURED: the description at post-piece-1 :1777-:1786 (pre-piece-1 :1583-:1592 + 194), +start 1783 = 1777 + 6. F6 CURED: the registration at post-piece-1 :1934-:1936 (pre-piece-1 :1740-:1742 + 194), +start 1940 = 1934 + 6; the old filing's 100-line arithmetic slip (1733+186 computed as 1819) named and dead.)

README.MD (F12 CURED — the single-line hunk, the line's own bytes the anchor; :82 verified verbatim at the census):

```diff
--- a/README.md
+++ b/README.md
@@ -82 +82 @@
-`kepric-calculate-mcp` serves the engine over stdio. All 32 ops ship as tools named `kepric_<op>` (hyphens normalized to underscores), generated at every server start from the engine's own subparser table and census-checked at 32: `kepric_add`, `kepric_subtract`, `kepric_multiply`, `kepric_divide`, `kepric_sum`, `kepric_count`, `kepric_sqrt`, `kepric_power`, `kepric_factorial`, `kepric_combination`, `kepric_proportion`, `kepric_mean`, `kepric_variance`, `kepric_stddev`, `kepric_max`, `kepric_min`, `kepric_median`, `kepric_quantile`, `kepric_wilson`, `kepric_binom_test`, `kepric_normal_cdf`, `kepric_normal_ppf`, `kepric_log`, `kepric_exp`, `kepric_log_factorial`, `kepric_log_combination`, `kepric_log_beta`, `kepric_chisquare`, `kepric_shuffle`, `kepric_derive_seed`, `kepric_find_peaks`, `kepric_bootstrap`.
+`kepric-calculate-mcp` serves the engine over stdio. All 33 ops ship as tools named `kepric_<op>` (hyphens normalized to underscores), generated at every server start from the engine's own subparser table and census-checked at 33: `kepric_add`, `kepric_subtract`, `kepric_multiply`, `kepric_divide`, `kepric_sum`, `kepric_count`, `kepric_sqrt`, `kepric_power`, `kepric_factorial`, `kepric_combination`, `kepric_proportion`, `kepric_mean`, `kepric_variance`, `kepric_stddev`, `kepric_max`, `kepric_min`, `kepric_median`, `kepric_quantile`, `kepric_wilson`, `kepric_binom_test`, `kepric_normal_cdf`, `kepric_normal_ppf`, `kepric_log`, `kepric_exp`, `kepric_log_factorial`, `kepric_log_combination`, `kepric_log_beta`, `kepric_chisquare`, `kepric_shuffle`, `kepric_derive_seed`, `kepric_find_peaks`, `kepric_bootstrap`, `kepric_sobol`.
```

CATALOG.PY (F7 CURED — the :300/:305 changes ONE hunk; F8 CURED — the :165 re-headed; every pre-image hyoka-verified against disk):

```diff
--- a/src/kepric_calculate/mcp/catalog.py
+++ b/src/kepric_calculate/mcp/catalog.py
@@ -1,4 +1,4 @@
-"""catalog.py — the catalog walk: the engine's subparser table rendered as the neutral 32-tool
+"""catalog.py — the catalog walk: the engine's subparser table rendered as the neutral 33-tool
 MCP catalog (Q-mcp-surface).
 
-Purpose: the catalog walk — the engine's subparser table rendered as the neutral 32-tool
+Purpose: the catalog walk — the engine's subparser table rendered as the neutral 33-tool
@@ -8,3 +8,3 @@
-Refuses when: the census fails — the table drifted from the 32-op law — the refusal naming
+Refuses when: the census fails — the table drifted from the 33-op law — the refusal naming
 the divergence; a walked op missing from the usage-guidance side-table refuses at the
 walk, the drift named.
@@ -64,3 +64,3 @@
-# The expected tool count — the 32-op law (Q-CALC-1's six arithmetic and counting +
-# Q-CALC-EXPANSION's 24 + the 0.4.0 inclusions find-peaks and bootstrap); the census refuses on divergence.
-_EXPECTED_TOOL_COUNT = 32
+# The expected tool count — the 33-op law (Q-CALC-1's six arithmetic and counting +
+# Q-CALC-EXPANSION's 24 + the 0.4.0 inclusions find-peaks, bootstrap, and sobol); the census refuses on divergence.
+_EXPECTED_TOOL_COUNT = 33
@@ -120,2 +120,3 @@
     "bootstrap": "The seeded percentile CI — use kepric_derive_seed for the seed; proportions ride kepric_wilson.",
+    "sobol": "Zero entropy by construction — no seed; the deterministic space-filling fill, kepric_shuffle for seeded permutation.",
 }
@@ -165,3 +166,3 @@
     Purpose: the neutral record's handler (the design's (b)) — a closure over the op's
-    bare engine name and run_op; the framework meets one adapter boundary, not 32
+    bare engine name and run_op; the framework meets one adapter boundary, not 33
     registrations; the trace line's op field stays the engine's bare name (the
@@ -300,7 +301,7 @@
-    Purpose: the startup census (the design's (b)) — the count (32 records, the 32-op
+    Purpose: the startup census (the design's (b)) — the count (33 records, the 33-op
     law), the enum side-table's ops and flags resolved against the walked schemas,
     every description non-empty; a divergence refuses doctrine-shaped (REFUSED /
     Found / Next-action — engine.py:108-111's shape) at import, failing
     loud at server start.
-    Refuses when: the count diverges from the 32-op law; a side-table op or flag is
+    Refuses when: the count diverges from the 33-op law; a side-table op or flag is
     absent from the walk's product; a description walked empty — the refusal naming
@@ -316,2 +317,2 @@
-            f"Expected: {_EXPECTED_TOOL_COUNT} catalog records (the 32-op law — Q-CALC-1's "
-            "six arithmetic and counting + Q-CALC-EXPANSION's 24 + the find-peaks and bootstrap inclusions)\n"
+            f"Expected: {_EXPECTED_TOOL_COUNT} catalog records (the 33-op law — Q-CALC-1's "
+            "six arithmetic and counting + Q-CALC-EXPANSION's 24 + the find-peaks, bootstrap, and sobol inclusions)\n"
```
(The :165 hunk's +start 166 = 165 + the guidance entry's +1; the merged census hunk's +start 301 = 300 + 1; the :316 hunk's +start 317 = 316 + 1. The RuntimeError's stale parser-table cite at :320 stays — the deferred finding, its aside corrected: the table ends at :1936 post-landings.)

SERVE.PY + __MAIN__.PY (F9 CURED — __main__ re-headed 4/4):

```diff
--- a/src/kepric_calculate/mcp/serve.py
+++ b/src/kepric_calculate/mcp/serve.py
@@ -1,3 +1,3 @@
-"""serve.py — the MCP seam: the catalog's 32 records registered as OunceMCP tools over stdio.
+"""serve.py — the MCP seam: the catalog's 33 records registered as OunceMCP tools over stdio.
 
-Purpose: the MCP seam — the 32 catalog records registered as OunceMCP tools over stdio;
+Purpose: the MCP seam — the 33 catalog records registered as OunceMCP tools over stdio;
@@ -293,3 +293,3 @@
 # The bootstrap — U2 composed as discovery="direct": the corpus's auto threshold (the
-# startup token budget) would hide the ruled 32-tool catalog behind search meta-tools;
-# direct holds the client-visible shape (the client sees all 32).
+# startup token budget) would hide the ruled 33-tool catalog behind search meta-tools;
+# direct holds the client-visible shape (the client sees all 33).
```

```diff
--- a/src/kepric_calculate/mcp/__main__.py
+++ b/src/kepric_calculate/mcp/__main__.py
@@ -1,4 +1,4 @@
-"""The -m entry — python -m kepric_calculate.mcp serves the 32 tools over stdio.
+"""The -m entry — python -m kepric_calculate.mcp serves the 33 tools over stdio.
 
-Purpose: the -m entry — python -m kepric_calculate.mcp serves the 32 tools over stdio through
+Purpose: the -m entry — python -m kepric_calculate.mcp serves the 33 tools over stdio through
 serve.main.
"""
```

TEST_MCP.PY (F10 CURED — the :659 and :687 hunks re-headed to their actual spans; the stale-31 cure carried):

```diff
--- a/tests/test_mcp.py
+++ b/tests/test_mcp.py
@@ -6,4 +6,4 @@
-below: serve.py's import-time registration of the 32 catalog records under the
+below: serve.py's import-time registration of the 33 catalog records under the
 Trace-return form — U1 answered: the str return refused at registration, TypeError
-at ouncemcp/core/server.py:1273; a registration refusal still errors the collection
-itself, the first and loudest signal), the census (list_tools' thirty-two definitions),
+at ouncemcp/core/server.py:1273; a registration refusal still errors the collection
+itself, the first and loudest signal), the census (list_tools' thirty-three definitions),
@@ -29,2 +29,2 @@
-form; the README's tool-name line (amendment #86's rider): the 31 kepric_<op>
+form; the README's tool-name line (amendment #86's rider): the 33 kepric_<op>
 names parsed from the README's MCP-section line, set-equal the live catalog's
@@ -32,2 +32,2 @@
-the count's pin (32) riding the census test); the wire's honest mapping (the
+the count's pin (33) riding the census test); the wire's honest mapping (the
 seam rows — the wire act's deleted one-off made durable, Q-refusal-error-split's
@@ -73,2 +73,2 @@
-# The registration fires HERE — serve.py's import-time registration of the 32 catalog
+# The registration fires HERE — serve.py's import-time registration of the 33 catalog
 # records under the Trace-return form (U1 answered: the str return refused at
@@ -659,5 +659,5 @@
 def test_list_tools_census() -> None:
-    """Test the registration's census — list_tools' thirty-two definitions (the 32-op
-    law; discovery='direct' the ruled client-visible shape)."""
+    """Test the registration's census — list_tools' thirty-three definitions (the 33-op
+    law; discovery='direct' the ruled client-visible shape)."""
     tools = asyncio.run(mcp_server.list_tools())
-    assert len(tools) == 32
+    assert len(tools) == 33
@@ -687,4 +687,4 @@
     """Test the README's tool-name line against the live catalog — set equality,
-    the doc == disk law (amendment #86's rider): the 32 kepric_<op> names parsed
+    the doc == disk law (amendment #86's rider): the 33 kepric_<op> names parsed
     from the README's MCP-section line (README.md:82 at this sitting; the marker
-    'census-checked at 32:' the line's anchor — exactly one line carries it),
+    'census-checked at 33:' the line's anchor — exactly one line carries it),
@@ -693,2 +693,2 @@
-    test holds doc == disk); the count's pin (32) rides the census test above —
+    test holds doc == disk); the count's pin (33) rides the census test above —
     the set equality catches the rename class a count-only pin misses."""
@@ -696 +696 @@
-    marker = "census-checked at 32:"
+    marker = "census-checked at 33:"
```

THE CLAUSE-8 TRACEABILITY (carried from the first filing, unchanged in substance): every census surface truthed at 33 landing WITH the registration in one apply; the stale-31 at test_mcp.py:29 cured at 33 (the jump named); the stale :320 cite deferred (the records stage's). The transient-findings forecast: piece 2 lands green at 154 (the census tests passing at 33), no interim red.
## Reported by shinko — 2026-12-17T14:34:27Z

THE SOBOL DESIGN — THE CURE, PART 3 (shinko, packet inclusions/sobol-design, 2026-12-17 — the KAT rows canonical: F2's pre-gate row re-pinned at 1,250,001; F11's hunk counts corrected to their bodies; the design COMPLETE at this filing's three parts)

```diff
--- a/tests/test_kat.py
+++ b/tests/test_kat.py
@@ -286,5 +286,32 @@
     ),
 ]
 
+# THE INCLUSIONS (the 0.4.0 ruling, 2026-12-14) — sobol third: the zero-entropy
+# low-discrepancy points; the first point the zero vector (pinned twice in the
+# captured prior art), the d=1 walk and the d=2 sample rows (the classic and
+# Joe-Kuo tables' agreement zone — the published sample output's own bytes).
+_SOBOL: list[tuple[tuple[str, ...], dict[str, Any]]] = [
+    (
+        ("sobol", "--dimensions=2", "--count=1"),
+        {"op": "sobol", "args": {"dimensions": "2", "count": "1"}, "result": [[0, 0]]},
+    ),
+    (
+        ("sobol", "--dimensions=1", "--count=8"),
+        {
+            "op": "sobol",
+            "args": {"dimensions": "1", "count": "8"},
+            "result": [[0], [0.5], [0.75], [0.25], [0.375], [0.875], [0.625], [0.125]],
+        },
+    ),
+    (
+        ("sobol", "--dimensions=2", "--count=4"),
+        {
+            "op": "sobol",
+            "args": {"dimensions": "2", "count": "4"},
+            "result": [[0, 0], [0.5, 0.5], [0.75, 0.25], [0.25, 0.75]],
+        },
+    ),
+]
+
 # THE REFUSAL ROWS — every refusal domain banked at the section-2 lists (argv, signature phrases).
 _REFUSALS: list[tuple[tuple[str, ...], tuple[str, ...]]] = [
@@ -432,3 +459,19 @@
         ("past the compute-cost ceiling", "the smaller B or the shorter values"),
     ),
+    # THE INCLUSIONS (2026-12-14) — sobol's ruled refusal domains: the d-ceiling
+    # (the classic table's extent, named), the non-positive dimensions and count,
+    # the non-integer forms riding _require_int's existing doctrine, and the
+    # count*dimensions pre-gate (the work bound refused BEFORE the first point).
+    (("sobol", "--dimensions=0", "--count=4"), ("a dimension count from 1 through 8",)),
+    (
+        ("sobol", "--dimensions=9", "--count=4"),
+        ("past the table's 8 dimensions", "the d-ceiling"),
+    ),
+    (("sobol", "--dimensions=1.5", "--count=4"), ("the int contract",)),
+    (("sobol", "--dimensions=2", "--count=0"), ("a non-positive point count",)),
+    (("sobol", "--dimensions=2", "--count=abc"), ("the int contract",)),
+    (
+        ("sobol", "--dimensions=8", "--count=1250001"),
+        ("past the compute-cost ceiling", "the smaller count or the fewer dimensions"),
+    ),
 ]
@@ -470,5 +513,11 @@
     _assert_trace(argv, expected)
 
 
+@pytest.mark.parametrize(("argv", "expected"), _SOBOL)
+def test_the_sobol_positives(argv: tuple[str, ...], expected: dict[str, Any]) -> None:
+    """The inclusions' third op — the dyadic d-tuple rows byte-asserted (the list-of-lists form)."""
+    _assert_trace(argv, expected)
+
+
 @pytest.mark.parametrize(("argv", "signatures"), _REFUSALS)
 def test_the_refusal_domains(argv: tuple[str, ...], signatures: tuple[str, ...]) -> None:
@@ -721,5 +770,28 @@
     assert second.stdout != first.stdout  # the different-seed proof — the streams differ
 
 
+def test_sobol_determinism_no_seed_axis() -> None:
+    """sobol dimensions=3 count=16 twice — ZERO ENTROPY (no seed at all), the
+    IDENTICAL RE-RUN bytes: the index the only driver, the purest determinism
+    in the engine."""
+    argv = ("sobol", "--dimensions=3", "--count=16")
+    first = _fire(*argv)
+    assert first.returncode == 0, first.stderr
+    second = _fire(*argv)
+    assert second.stdout == first.stdout  # the determinism proof — identical trace bytes
+
+
+def test_sobol_first_power_of_two_coordinates_distinct() -> None:
+    """sobol dimensions=1 count=8 — the first 2^3 points' dimension-1 coordinates
+    are k/2^3 for k = 0..7 (the bit-reversal permutation): DISTINCT by
+    construction, the low-discrepancy property pinned in-form."""
+    first = _fire("sobol", "--dimensions=1", "--count=8")
+    assert first.returncode == 0, first.stderr
+    coords = [row[0] for row in json.loads(first.stdout)["result"]]
+    assert len(coords) == 8
+    assert len(set(coords)) == 8  # the first-2^m distinct property
+    assert set(coords) == {k / 8 for k in range(8)}  # the dyadic partition, exactly
+
+
 def test_the_exp_residue_three_part_refusal_never_a_traceback() -> None:
     """exp 1000 — the ruled unrepresentable refusal (FR-MEM-0496's cure), never a traceback."""
```

(HUNK A: 2 leading (:286-:287) + 1 blank leading... CAREFUL — the canonical span: leading context :286-:288 (`    ),` / `]` / blank — 3 lines), then 27 inserted (the comment 4 + the _SOBOL block 22 + the trailing blank 1), then trailing context :289-:290 (the REFUSALS comment + the def line — 2 lines). Old: 5 (:286-:290); new: 32 (5 + 27). HEADER: @@ -286,5 +286,32 @@ ✓ F11's A canonical. HUNK B: 2 leading (:432-:433) + 16 inserted + 1 trailing (:434) — 3 old / 19 new; the +start 459 = 432 + 27 ✓ hyoka-verified CLEAN, the F2 CURE at the pre-gate row (count=1250001). HUNK C: 3 leading (:470-:472) + 6 inserted + 2 trailing (:473-:474) — 5 old / 11 new; the +start 513 = 470 + 27 + 16 ✓ F11's C canonical. HUNK D: 3 leading (:721-:723) + 23 inserted + 2 trailing (:724-:725) — 5 old / 28 new; the +start 770 = 721 + 27 + 16 + 6 ✓ F11's D canonical.)

=== THE CLAUSE-9 TRACEABILITY (corrected) ===
3 positives + 6 refusal rows + 2 property tests = 11 rows (the priced ~8-10, the overshoot disclosed and attack-accepted); the pre-gate row now TRUE: 1,250,001 × 8 = 10,000,008 > 10,000,000 (the boundary 1,250,000 × 8 = 10,000,000 exactly — allowed under the gate's <=; the first-filing's copied count named dead); the positives and properties runnable under the F1-cured lane (dim 1 the constant column). THE BATTERY AT THE CLOSE: 165 (154 + 11), whole-green — now reachable: the F1 cure unblocks every row.

=== THE PLACEMENT ORDER + THE CLOSE (unchanged from the first filing, carried) ===
1 → PIECE 1 (part 1's two hunks; 154 green at the seam). 2 → PIECE 2 (part 2's hunks, ONE apply per file-set — the registration + the riders together; 154 green, the census at 33). 3 → PIECE 3 (part 3's four hunks; the KAT grown). THE CLOSE (kensho's verify increment): the battery 165/165 green, ruff zero findings, pyright 0/0/0, zero ignores.

THE CURED DESIGN COMPLETE — three parts on this packet, canonical, zero decisions left: the twelve findings answered, the values unchanged (attack-verified), the lane cured, the row true, the headers counted. The attack seat re-attacks THIS filing; the placement sequences behind the clean.
## Reported by shinko — 2026-12-17T14:51:58Z

THE SOBOL DESIGN — THE CURE, PART 4 (shinko, packet inclusions/sobol-design, 2026-12-17 — the re-attack's three localized defects corrected; this event supersedes ONLY the three defective hunks named below; every other hunk in parts 1-3 stands as filed)

1. ENGINE.PY, the PROVENANCE hunk (the false "+4" corrected to +3 — the body: 6 context + 2 removed + 5 added = 11 new; hyoka's own first-attack cure carried the 12 forward, both seats' slips named): canonical `@@ -77,8 +79,11 @@` — the body UNCHANGED from part 2 (the six leading context lines :77-82, the two removed :83-84, the five added). THE DERIVED CELLS: the description hunk `@@ -1777,10 +1782,10 @@` (+start 1782 = 1777 + 2 + 3); the registration hunk `@@ -1934,3 +1939,7 @@` (+start 1939 = 1934 + 5). THE BODIES OF BOTH UNCHANGED — only the headers' +starts corrected.

2. __MAIN__.PY (the cure-introduced stray `"""` dropped — the first filing's 4-line body canonical):
```diff
--- a/src/kepric_calculate/mcp/__main__.py
+++ b/src/kepric_calculate/mcp/__main__.py
@@ -1,4 +1,4 @@
-"""The -m entry — python -m kepric_calculate.mcp serves the 32 tools over stdio.
+"""The -m entry — python -m kepric_calculate.mcp serves the 33 tools over stdio.
 
-Purpose: the -m entry — python -m kepric_calculate.mcp serves the 32 tools over stdio through
+Purpose: the -m entry — python -m kepric_calculate.mcp serves the 33 tools over stdio through
 serve.main.
```
(old side: :1, :2 blank, :3, :4 serve.main. = 4; new: 4; the stray fifth line dead.)

3. TEST_MCP.PY, the :6 hunk (the cure-introduced misplacement — the +below line moved to its position; the at-line restored to plain context — it never changed):
```diff
--- a/tests/test_mcp.py
+++ b/tests/test_mcp.py
@@ -6,4 +6,4 @@
-below: serve.py's import-time registration of the 32 catalog records under the
+below: serve.py's import-time registration of the 33 catalog records under the
 Trace-return form — U1 answered: the str return refused at registration, TypeError
     at ouncemcp/core/server.py:1273; a registration refusal still errors the collection
-itself, the first and loudest signal), the census (list_tools' thirty-two definitions),
+itself, the first and loudest signal), the census (list_tools' thirty-three definitions),
```
(old side: :6 below / :7 Trace / :8 at / :9 itself = 4 lines, :8 plain context; new: 4; the docstring's sentence order preserved — the silent-tear class dead.)

THE HONEST NOTE: the two cure-introduced slips (the stray line, the misplaced +) were transcription faults at the filing seat — the diff-composition discipline's own lesson: the body's line ORDER is semantic, not cosmetic. The re-attack's catch the pipeline paying. The values still stand (twice attack-verified); the placement sequences behind the next clean.
## Reported by shinko — 2026-12-17T15:04:11Z

THE SOBOL DESIGN — THE CURE, PART 5 (shinko, packet inclusions/sobol-design, 2026-12-17 — the third cycle's single finding corrected: the test_mcp :6 hunk's at-line context restored FLUSH, the four spurious content spaces dead; this event supersedes ONLY that hunk; every other hunk in parts 1-4 stands as filed)

```diff
--- a/tests/test_mcp.py
+++ b/tests/test_mcp.py
@@ -6,4 +6,4 @@
-below: serve.py's import-time registration of the 32 catalog records under the
+below: serve.py's import-time registration of the 33 catalog records under the
 Trace-return form — U1 answered: the str return refused at registration, TypeError
 at ouncemcp/core/server.py:1273; a registration refusal still errors the collection
-itself, the first and loudest signal), the census (list_tools' thirty-two definitions),
+itself, the first and loudest signal), the census (list_tools' thirty-three definitions),
```
(The at-line: the single leading space is the CONTEXT MARKER ONLY — the content flush at column zero, matching tests/test_mcp.py:8's disk bytes; the part-4 transcription's four spurious spaces dead. The old side: :6 / :7 / :8 / :9 = 4 lines; the new side: 4; the order and the sentence structure unchanged from part 4.)

THE CURE COMPLETE at this part: the design's canonical set = parts 1-3 + part 4's three header/body corrections + this part's one-line restoration. The re-attack's fourth cycle verifies; the placement sequences behind the clean.
