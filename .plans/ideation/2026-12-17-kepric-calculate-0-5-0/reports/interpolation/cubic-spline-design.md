<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — interpolation/cubic-spline-design

**Route:** kepric-calculate-0-5-0 (executing) | **Events:** 5 | **Reports:** 4

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-18T01:52:49Z |
| 2 | report | shinko | 2026-12-18T01:53:26Z |
| 3 | report | shinko | 2026-12-18T02:09:55Z |
| 4 | report | shinko | 2026-12-18T02:18:51Z |
| 5 | report | shinko | 2026-12-18T02:34:09Z |
## Reported by shinko — 2026-12-18T01:53:26Z

THE CUBIC-SPLINE DESIGN — the engine's 34th op (composed at the convenor's seat, 2026-12-17; the ground the byte-true census, every touch site read verbatim; the math hand-derived, the dyadic cases verified through the float chain).

=== (1) THE OP'S CONTRACT ===

NAME: cubic-spline (Q-op-name-form ruled, 2026-12-17 — the hyphen convention, the ninth multi-word op; the CubicSpline concept keeps its scipy lineage in the provenance prose).
FLAGS: --xs (the knot x-coordinates — a JSON array of finite numbers), --ys (the knot y-values — a JSON array of finite numbers), --at (the query point — a number as a string). All three required.
RESULT: S(at) — the natural cubic spline's value at the query: a SCALAR through _emit (the int-coercion law at result: an integral float carries no .0).
THE THREE LAWS (each a docstring law):
  L1 THE NATURAL BOUNDARY FIXED: S''(x_0) = S''(x_{n-1}) = 0 — the second derivative zero at both ends; no knob, no flag, never clamped, never not-a-knot.
  L2 THE UNIFORM-GRID LAW: adjacent spacing compared EXACTLY (xs[i+1] - xs[i] == h for every i, h the first spacing) — a tolerance would be a knob; the refusal teaches the dyadic cure (integer indices, halves, quarters — the decimal grid [0, 0.1, 0.2, 0.3] is NOT exactly spaced in float and refuses).
  L3 THE DEGENERATE-KNOT CLASSES: fewer than three knots refused (a two-knot "spline" is the straight line — refused, never served under the cubic name); non-strictly-increasing xs refused (a duplicate or decreasing knot carries no segment); the query outside [x_0, x_{n-1}] refused (the spline interpolates, NEVER extrapolates — the honest boundary); mismatched lengths refused (the knots are pairs); at not a number refused (the type contract); the array/finiteness contracts ride _require_numeric_array's existing doctrine.
THE WELL-DEFINED EDGES: at an exact knot -> the knot's y (the identity case, S(t=1) = y[i+1] exactly — the (t³-t) term vanishes at t=1 and the (s³-s) term at t=0); at either boundary knot -> its y.

=== (2) THE MATH (the method fixed) ===

The interior second derivatives M_1..M_{n-2} (M_0 = M_{n-1} = 0, L1) solve the tridiagonal system, uniform h:
  M[i-1] + 4*M[i] + M[i+1] = (6/h²) * (y[i-1] - 2*y[i] + y[i+1]),  i = 1..m, m = n-2.
THE THOMAS RECURRENCES (scalar passes over the diagonals — NO matrix type, zero-dependency):
  forward: c'[1] = 1/4, d'[1] = r[1]/4; for j = 2..m: w = 4 - c'[j-1]; c'[j] = (1/w if j < m else 0); d'[j] = (r[j] - d'[j-1]) / w
  back: M[m] = d'[m]; M[j] = d'[j] - c'[j] * M[j+1] for j = m-1..1 (the natural boundary encoded: M[m+1] = 0 makes the uniform formula exact at j = m).
THE EVALUATION on the segment [x[i], x[i+1]] containing at (the first segment whose right end >= at), t = (at - x[i]) / h:
  S = y[i]*(1-t) + y[i+1]*t + (h²/6) * ( M[i]*((1-t)³ - (1-t)) + M[i+1]*(t³ - t) )
VERIFIED PROPERTIES (hand-derived): S(t=0) = y[i] and S(t=1) = y[i+1] exactly (the identity cases); S''(x) interpolates the M linearly (the spline's defining law); the whole chain pure +,-,*,/ — no libm transcendental, no entropy, no seed: same inputs the same bytes (the platform law's strongest class, sobol's precedent).
FLOAT-EXACTNESS CHECK (the KAT rows' dyadic guarantee, derived through the actual float chain): (1) xs=[0,1,2,3], ys=[0,3,2,0]: r[1] = 6*(0-6+2)/1 = -24, r[2] = 6*(3-4+0)/1 = -6; forward: d'[1] = -6, c'[1] = 1/4; w = 3.75, d'[2] = (-6-(-6))/3.75 = 0, c'[2] = 0; back: M[2] = 0, M[1] = -6 - 0.25*0 = -6 -> M = [0,-6,0,0]. at=1.5: segment i=1, t=0.5: S = 3*0.5 + 2*0.5 + (1/6)*((-6)*(0.125-0.5) + 0*(0.125-0.5)) = 2.5 + (fl(1/6))*2.25. fl(1/6)*2.25: the product's true value 0.3750000000000000034 rounds to 0.375 EXACTLY (error 3.4e-18 vs half-spacing 5.5e-17 at 0.375) -> S = 2.875 EXACT (23/8, dyadic). (2) xs=[0,0.5,1.0], ys=[1,2,4]: h=0.5, r[1] = 6*(1-4+4)/0.25 = 24, M[1] = 24/4 = 6; at=0.75: t=0.5: S = 2*0.5 + 4*0.5 + (0.25/6)*(6*(-0.375) + 0) = 3 + fl(1/24)*(-2.25); fl(1/24)*2.25 rounds to 0.09375 EXACTLY (error 8.5e-19 vs half-spacing 6.9e-18) -> S = 2.90625 EXACT (dyadic). (3) the offset invariance: xs=[10,11,12,13] with the same ys and at=11.5 lands the same M (h identical) and t=0.5 -> S = 2.875 (the M system depends on h only, the evaluation on the local t).

=== (3) THE CANONICAL HANDLER (the placement's byte source) ===

Lands in engine.py AFTER _cmd_sobol's return (line 1779) and BEFORE _build_parser (line 1782) — the two blank lines 1780-1781 preserved, the handler inserted between (the file's handler order = the op registration order).

def _cmd_cubic_spline(args: argparse.Namespace) -> int:
    """cubic-spline — the natural cubic spline's value at a query point.

    Purpose: the natural cubic spline interpolating the knots (xs, ys),
    evaluated at the query point at — the sub-sample interpolation
    composing ON find-peaks (the peak's between-samples shape:
    find-peaks names the sample index, the spline prices the value
    between the samples). THE METHOD FIXED: the natural spline — the
    second derivative ZERO at both end knots (the natural boundary, no
    knob, never clamped, never not-a-knot); the interior system
    M[i-1] + 4*M[i] + M[i+1] = (6/h^2)*(y[i-1] - 2*y[i] + y[i+1])
    solved by the Thomas algorithm's scalar passes over the diagonals
    (forward elimination, back substitution — one-dimensional lists
    only, NO matrix type, zero-dependency); the evaluation the
    second-derivative form S(t) = y[i]*(1-t) + y[i+1]*t + (h*h/6) *
    (M[i]*((1-t)**3 - (1-t)) + M[i+1]*(t**3 - t)) at t = (at -
    xs[i]) / h — pure +,-,*,/ arithmetic through the whole chain
    (no libm transcendental, no entropy, no seed: platform-stable
    bytes by construction). The query at an exact knot returns the
    knot's value (the identity case); at either boundary, its knot's.
    Refuses when: xs or ys is not a JSON array of finite numbers; the
    arrays carry fewer than three knots (a two-knot spline is the
    straight line — refused, never served under the cubic name); the
    lengths mismatch (the knots are pairs); the knots are not strictly
    increasing (a duplicate or decreasing knot carries no segment);
    the adjacent spacing is not EXACTLY uniform (the exact-compare
    law: a tolerance would be a knob; the decimal grid [0, 0.1, 0.2,
    0.3] is not exactly spaced in float and refuses — pass dyadic
    spacing, integer indices the canonical form); the query is outside
    the knot range (the spline interpolates, never extrapolates); at
    is not a number.
    Re-run: deterministic — the same inputs yield the same trace
    bytes.
    Touches: stdout only.
    Provenance: the 0.5.0 deepening ruling (2026-12-17) — the parked
    CubicSpline candidate's satisfaction at its fired trigger (the
    0.4.0 arc landed, the interpolation story ruled the next
    deepening), composing ON the landed find-peaks op; the name
    Q-op-name-form's ruling (the engine's hyphen convention; the
    CubicSpline concept the scipy lineage in the records).
    """
    xs = _require_numeric_array(str(args.xs), "cubic-spline")
    if xs is None:
        return 1
    ys = _require_numeric_array(str(args.ys), "cubic-spline")
    if ys is None:
        return 1
    if len(xs) != len(ys):
        return _refuse(
            expected="xs and ys as JSON arrays of the same length (a spline's knots are pairs)",
            found=(
                f"xs carries {len(xs)} knots and ys carries {len(ys)} values — "
                "the arrays must pair one-to-one"
            ),
            next_action="pass xs and ys of the same length (at least three pairs)",
        )
    if len(xs) < 3:
        return _refuse(
            expected=(
                "at least three knots (a natural cubic spline needs one interior knot to "
                "carry curvature)"
            ),
            found=(
                f"xs='{args.xs}' — carries {len(xs)} knots, fewer than three (a two-knot "
                "spline is the straight line, never this op's answer)"
            ),
            next_action="pass at least three knots — the straight line between two points is not this op",
        )
    for i in range(len(xs) - 1):
        if xs[i + 1] <= xs[i]:
            return _refuse(
                expected=(
                    "xs as strictly increasing knots (each knot greater than the last — "
                    "a duplicate or decreasing knot carries no segment)"
                ),
                found=(
                    f"xs='{args.xs}' — the knot at index {i + 1} does not exceed the one "
                    "before it"
                ),
                next_action="pass strictly increasing xs — sort the knots and drop duplicates first",
            )
    h = xs[1] - xs[0]
    for i in range(1, len(xs) - 1):
        if xs[i + 1] - xs[i] != h:
            return _refuse(
                expected=(
                    "xs with EXACTLY uniform adjacent spacing (every adjacent difference "
                    "equal — the exact-compare law, a tolerance would be a knob)"
                ),
                found=(
                    f"xs='{args.xs}' — the spacing at index {i + 1} differs from the first "
                    "(the exact-compare law: the decimal grid [0, 0.1, 0.2, 0.3] is not "
                    "exactly spaced in float)"
                ),
                next_action=(
                    "pass dyadic spacing — integer indices the canonical form, halves and "
                    "quarters exact — or rescale the knots to a uniform grid"
                ),
            )
    at = _parse_number(str(args.at))
    if at is None:
        _refuse_operand("at", str(args.at))
        return 1
    if at < xs[0] or at > xs[-1]:
        return _refuse(
            expected=(
                f"at inside the knot range [{xs[0]}, {xs[-1]}] (the spline interpolates, "
                "never extrapolates)"
            ),
            found=(
                f"at='{args.at}' — outside the knot range [{xs[0]}, {xs[-1]}] (the honest "
                "boundary: the spline's segments span the knots only)"
            ),
            next_action=(
                f"query between {xs[0]} and {xs[-1]} — or extend the knots first if the "
                "outside value is wanted"
            ),
        )
    m = len(xs) - 2
    six_over_h2 = 6.0 / (h * h)
    cp: list[float] = []
    dp: list[float] = []
    for i in range(1, m + 1):
        rhs = six_over_h2 * (ys[i - 1] - 2.0 * ys[i] + ys[i + 1])
        if i == 1:
            cp.append(1.0 / 4.0)
            dp.append(rhs / 4.0)
        else:
            w = 4.0 - cp[i - 2]
            cp.append(1.0 / w if i < m else 0.0)
            dp.append((rhs - dp[i - 2]) / w)
    seconds: list[float] = [0.0] * len(xs)
    for j in range(m, 0, -1):
        seconds[j] = dp[j - 1] - cp[j - 1] * seconds[j + 1]
    i = 0
    while at > xs[i + 1]:
        i += 1
    t = (at - xs[i]) / h
    value = (
        ys[i] * (1.0 - t)
        + ys[i + 1] * t
        + (h * h / 6.0)
        * (seconds[i] * ((1.0 - t) ** 3 - (1.0 - t)) + seconds[i + 1] * (t ** 3 - t))
    )
    return _emit("cubic-spline", args, value)

DOOR ORDER: the array contracts (xs then ys) -> the lengths -> the too-few -> the strictly-increasing -> the uniformity (h defined after the increasing pass — h > 0 guaranteed, no division by zero) -> at's number contract -> the range door. The strict-increase pass runs BEFORE h is taken: [5,5,5] dies at the duplicate door, never reaching a zero-h division; [0,1,1,2] dies at index 2. The uniformity pass's float-trap ([0,0.1,0.2,0.3]) is the TEACHING row — the refusal names the decimal grid by example.
TYPING (pyright strict, the _require_numeric_array precedent's or-chain narrowing): xs/ys list[int | float]; the pair-validation narrowing rides the existing pattern; cp/dp/seconds list[float]; value float; _emit's signature int | float satisfied.

=== (4) THE KAT ROWS (14: 6 positives + 1 property + 7 refusals; the battery 165 -> 179, the KAT 142 -> 155 — the composition's priced band's top, honest) ===

POSITIVES (the _CUBIC_SPLINE table, after _SOBOL's at :293-314; the section comment: THE DEEPENING (the 0.5.0 ruling, 2026-12-17) — cubic-spline: the natural cubic spline at a query point, the sub-sample story composing on find-peaks; the dyadic values EXACT through the float chain (the derivations at (2))):
  1. ("cubic-spline", "--xs=[0,1,2,3]", "--ys=[0,3,2,0]", "--at=1.5") -> {"op": "cubic-spline", "args": {"xs": "[0,1,2,3]", "ys": "[0,3,2,0]", "at": "1.5"}, "result": 2.875}  (the primary story)
  2. ("--xs=[0,1,2,3]", "--ys=[0,3,2,0]", "--at=1") -> "result": 3  (the knot identity; the int coercion at result)
  3. ("--at=0") on the same knots -> "result": 0  (the left boundary)
  4. ("--at=3") on the same knots -> "result": 0  (the right boundary)
  5. ("--xs=[10,11,12,13]", "--ys=[0,3,2,0]", "--at=11.5") -> "result": 2.875  (the offset invariance)
  6. ("--xs=[0,0.5,1.0]", "--ys=[1,2,4]", "--at=0.75") -> "result": 2.90625  (the fractional h)
PROPERTY (after test_sobol_first_power_of_two_coordinates_distinct, ~:793):
  test_cubic_spline_determinism — fire twice, the identical stdout bytes (the find_peaks_determinism form).
REFUSALS (in the _REFUSALS table after sobol's rows :465-476; the section comment: THE DEEPENING (2026-12-17) — cubic-spline's refusal domains):
  7. ("--xs=[0,1]", "--ys=[1,2]", "--at=0.5") -> ("fewer than three", "straight line")
  8. ("--xs=[0,1,1,2]", "--ys=[1,2,3,4]", "--at=2") -> ("strictly increasing", "duplicate")
  9. ("--xs=[0,1,3]", "--ys=[1,2,3]", "--at=2") -> ("uniform adjacent spacing", "exact-compare")
  10. ("--xs=[0,0.1,0.2,0.3]", "--ys=[1,2,3,4]", "--at=0.2") -> ("exact-compare", "dyadic")  (the float-trap teaching row)
  11. ("--xs=[0,1,2]", "--ys=[1,2]", "--at=1") -> ("same length", "pair")
  12. ("--xs=[0,1,2]", "--ys=[0,3,2]", "--at=3.5") -> ("knot range", "never extrapolates")
  13. ("--xs=[0,1,2]", "--ys=[1,NaN,3]", "--at=1") -> ("finiteness contract", "finite numbers")
  14. ("--xs=[0,1,2]", "--ys=[1,2,3]", "--at=abc") -> ("at as a number", "prose")

=== (5) THE CENSUS RIDERS (every site, 33 -> 34; the riders ride the BUILD increment — the 17th-amendment lesson, never deferred) ===

engine.py: :21-24 THE RULED SHAPE "33 deterministic ops" -> "34" + the clause "+ the 0.5.0 deepening's cubic-spline"; :46-73 the REFUSALS' domain bullet extends "...or the cubic-spline's knots fewer than three, mismatched, non-increasing, or non-uniformly spaced, its query outside the knot range"; :79-89 the census line "30 -> 31 -> 32 -> 33 here" -> "... 34 here" + the DEEPENING PROVENANCE sentence after the INCLUSIONS block; :1786-1790 the parser description "33" -> "34" + the deepening clause.
THE PARSER BLOCK (after sobol's :1942-1945, before `return parser` :1946 — NO blank line, matching the file's actual spacing):
    sub = subparsers.add_parser("cubic-spline", help="the natural cubic spline's value at a query point between uniform knots")
    sub.add_argument("--xs", required=True, help="the knot x-coordinates (a JSON array of at least three strictly increasing, exactly uniformly spaced finite numbers)")
    sub.add_argument("--ys", required=True, help="the knot y-values (a JSON array of finite numbers, the same length as xs)")
    sub.add_argument("--at", required=True, help="the query point (a number inside the knot range, as a string)")
    sub.set_defaults(handler=_cmd_cubic_spline)
catalog.py: :64-66 the pin 33 -> 34 + the law comment's clause; :88-123 the guidance entry after sobol's — "cubic-spline": "Uniform-grid knots only; the query must lie inside the span — pair with kepric_find_peaks to name the peaks first."; :302-306 and :315-323 the census prose's 33s -> 34 (the refusal text's law clause extends).
test_mcp.py: :660 the docstring "thirty-three" -> "thirty-four"; :663 len(tools) == 34; :688-694 the docstring's 33s -> 34; :696 the marker "census-checked at 33:" -> "census-checked at 34:".
README.md: :12 "33 operations" -> "34 operations"; :19 the new bullet after the inclusions bullet — "- **The 0.5.0 deepening**: cubic-spline (the natural cubic spline's value at a query point — uniform knots, the sub-sample interpolation on find-peaks)"; :20 "the same 33" -> 34; :83 "All 33 ops" -> 34, "census-checked at 33:" -> 34, the name list gains kepric_cubic_spline at the tail; :117 "**33 ops** — ... (find-peaks, bootstrap, sobol):" -> "**34 ops** — ... (find-peaks, bootstrap, sobol), the 0.5.0 deepening (cubic-spline):"; :153 the 34th row after sobol's — "| `cubic-spline` | the natural cubic spline's value at a query point between uniform knots |".
serve.py :1/:3 and __main__.py :1/:3: "33" -> "34" (the op-count strings).

=== (6) THE PLACEMENT PLAN (the progressive protocol — twelve steps, each ONE patch, the code handed inline, ZERO decisions) ===

1. the handler (engine.py, the insertion between :1779 and :1782); 2. the parser block; 3. the head truths (the RULED SHAPE + the REFUSALS extension + the provenance); 4. the parser description; 5. catalog.py (the pin + the guidance + the census prose); 6. serve.py + __main__.py; 7. test_mcp.py (the pins + the marker); 8. README.md (the five count sites + the bullet + the table row); 9. the KAT positives table; 10. the KAT refusal rows; 11. the property test; 12. the close (the battery at 179, ruff zero findings, pyright 0/0/0).
Each step: the final bytes composed inline in the dispatch (the convenor resolves the design into final bytes), the member applies verbatim (minor corrections of patching only — the standing rendering note: restore stripped context-marker spaces; the content never changes), the disk the truth between every step.

THE ATTACK'S CHARTER (hyoka, the cycles until clean — per the decomposed-dispatch law, piecewise): the math (the system, the recurrences, the evaluation form, the float-exactness claims at (2) — every value re-derived independently), the door order (the edge cases: [5,5,5], [0,1,1,2], [2,1,0], the zero-h class, the boundary queries, at == an exact knot), the canonical handler (the docstring's honesty, the typing), the KAT rows' expected bytes (the dyadic claims), the riders' completeness (every 33 on every named site), the refusal texts' teaching quality.
## Reported by shinko — 2026-12-18T02:09:55Z

THE CURE — attack cycle 1's six findings addressed (the design seat's amendment; every cure exact, the findings referenced by number).

CURE 1 (finding 1, BLOCKING — the h*h scale door): the door order amended — after the uniformity pass, before the at parse, the scale door lands:
    if h * h == 0.0 or not math.isfinite(h * h):
        return _refuse(
            expected=(
                "knots whose spacing scale is representable (the uniform spacing h carries h*h "
                "within the finite float range — the second-derivative system divides by h*h)"
            ),
            found=(
                f"xs='{args.xs}' — the spacing h={h} carries h*h outside the representable "
                "range (zero by underflow or infinite by overflow — the subnormal degenerate)"
            ),
            next_action=(
                "rescale the knots to a normal spacing (integer indices the canonical form) "
                "— the scale, not the values, is the failure"
            ),
        )
THE DOCSTRING's Refuses-when gains: "the arrays empty (no spline of nothing — the array contract's existing doctrine); the spacing's square outside the representable range (h*h underflowing to zero or overflowing to infinity — the system divides by h*h)". THE REFUSALS rider clause extends: "...or the cubic-spline's knots fewer than three, mismatched, non-increasing, non-uniformly spaced, its spacing's square outside the representable range, its query outside the knot range". THE KAT row 15: ("cubic-spline", "--xs=[0,1e-200,2e-200]", "--ys=[1,2,3]", "--at=1e-200") -> ("representable", "rescale"). THE COUNTS RE-PRICED: the KAT 142 -> 156 (14 driven rows: 6 positives + 8 refusals), the battery 165 -> 180 (156 + 1 property + 19 MCP + 4 error-lane) — one past the composed projection's top, the actual judged at the gate per the 0.4.0 precedent.

CURE 2 (finding 2, BLOCKING — the pow elimination, byte-neutral): the evaluation amended — u = 1.0 - t taken once, the cubic terms as u*u*u - u and t*t*t - t (pure +,-,* — the libm pow() lane dead, the platform-stability claim true of the code):
    i = 0
    while at > xs[i + 1]:
        i += 1
    t = (at - xs[i]) / h
    u = 1.0 - t
    value = (
        ys[i] * u
        + ys[i + 1] * t
        + (h * h / 6.0) * (seconds[i] * (u * u * u - u) + seconds[i + 1] * (t * t * t - t))
    )
    return _emit("cubic-spline", args, value)
The docstring's method clause re-worded: "pure +,-,* arithmetic through the whole chain (the cubic terms as repeated multiplication — no power operator, no libm transcendental, no entropy, no seed: platform-stable bytes by construction)".

CURE 3 (finding 3, BLOCKING — the riders extended, ten sites): catalog.py :1/:4/:8 (the module docstring's 33s -> 34) and :307 (the _census docstring's "33 records, the 33-op law" -> 34); serve.py :294/:295 (the in-file 33s -> 34); test_mcp.py :6/:9 (the module docstring's 33s -> 34) and :29/:32 (the comment sites -> 34). The rider census now: engine.py (5 sites), catalog.py (8), serve.py (4: :1/:3/:294/:295), __main__.py (2), test_mcp.py (8: :6/:9/:29/:32/:660/:663/:688-694/:696), README.md (7) — thirty-four sites whole, the charter "every site, 33 -> 34" held.

CURE 4 (finding 4, transcription — the derivation's intermediates corrected): fl(1/6) sits BELOW 1/6 (6004799503160661 x 2^-54 = 0.166666666666666657414808128123695), so the true product is 0.375 - 3*2^-57 = 0.37499999999999997918, the error 2.08e-17 against the half-spacing 2.77e-17 (the full spacing at 0.375 is 5.55e-17) -> rounds to 0.375 EXACT; case 2: fl(1/24) below 1/24, the error 5.2e-18 against the half-spacing 6.9e-18 -> rounds to 0.09375 EXACT. The conclusions byte-true (the attack's own trace); the derivation text corrected to the true numbers — the design doc's float-exactness section amended by this event.

CURE 5 (finding 5, prose — the stale cite): the test_mcp.py :688-694 rider band's docstring rewritten with the cite truthed: the marker sits at README.md:83 today, :84 after the deepening bullet's insertion — the docstring's cite reads "README.md:84 at this sitting" in the rider's final bytes.

CURE 6 (finding 6, prose — the empty-array clause): the docstring's Refuses-when names the empty arrays explicitly (find-peaks' sibling form), riding _require_numeric_array's existing doctrine — folded into Cure 1's docstring amendment above.

THE CURED DESIGN'S STATE: the contract unchanged (the three laws, the flags, the doors — the scale door the fourth refusal law's underflow/overflow class); the math unchanged (the system, the recurrences — the attack re-derived them clean); the evaluation's form byte-neutral on all rows; the KAT at 15 rows (156/180); the riders at thirty-four sites. The re-attack fires piecewise on the cures.
## Reported by shinko — 2026-12-18T02:18:51Z

THE CURE (cycle 2's five residuals) — each a clause or a character in the design's text; the code verified clean at cycle 2 (zero BLOCKING, the scale door and the pow elimination trace-true).

F7 (transcription): the factorization corrected — fl(1/6) = 6004799503160661 x 2^-55 = 0.166666666666666657414808128123695 (the x 2^-54 form was 1/3 — double the stated decimal; one exponent, the attack's catch exact).
F8 (transcription): the method clause restored — "pure +,-,*,/ arithmetic" (the chain divides: t = (at - xs[i]) / h, six_over_h2 = 6.0 / (h * h), the /4.0 and /w elimination steps; the "/" never dropped from the claim again).
F9 (prose): the scale refusal's label corrected — "the scale degenerate (h*h zero by underflow or infinite by overflow)" in both the found-text and the docstring clause; the "subnormal" word dropped (neither caught end is subnormal — the truly subnormal band is the one the door does NOT catch).
F10 (prose): the mid-band named — the docstring's Refuses-when gains: "the subnormal-scale band (h*h representable but 6/h*h past the finite range) lands the representable-range refusal at emission — the honest degraded lane, never a silent inf or nan in the trace" (the mid-band's landing verified at engine.py:195-200 by the attack, _emit's non-finite guard).
F11 (prose): the rider census truthed — THIRTY-THREE sites (the "thirty-four" was the op-count coincidence, not the count; README's census line counted once — the marker and the name list one site).

THE DESIGN'S STATE: the contract, the math, the code — clean at cycle 2's walk; the text now cured of its five residuals. The re-attack fires on the cures.
## Reported by shinko — 2026-12-18T02:34:09Z

THE CURE (cycle 3's two prose residuals) — two clauses; the blocking and transcription classes dead since cycle 2.

FINDING 13 (the label): the mid-band's label corrected — "the TINY-SCALE band (h*h representable — normal or subnormal — but 6/h*h past the finite range) lands the representable-range refusal at emission — the honest degraded lane, never a silent inf or nan in the trace". The "subnormal-scale" label dropped (the band's top at h ≈ 1.85e-154 carries h*h NORMAL at 3.42e-308; the truly subnormal band tops at ~1.5e-154 — the attack's trace, the boundary named).
FINDING 12 (the scoping + the unnamed class): the identity claim scoped — "the query at an exact knot returns the knot's value WITHIN THE REPRESENTABLE SCALE BANDS — the degraded bands (the tiny-scale band and the data-scale band) refuse at emission instead: the honest degraded lane, the knot's y never silently mangled in the trace". The data-scale band NAMED — "the data-scale band: the second-difference's scale (the y-magnitudes' span x 6/h*h) past the finite range mid-solve (e.g. xs=[0,1e-100,2e-100], ys=[0,1e200,0]) — the range refusal at emission, the same honest lane".

ALSO RECORDED (the attack's own filing, the ledger's growth): FR-MEM-0041 — the junro query packets lane served one of this design packet's three report events (the two cure events at packets.jsonl lines 7/10 unserved through the query lane; the projection carried them whole) — the U9 read-lag class at the packet lane, noted for the collaborator's ledger.

THE DESIGN'S STATE: the code clean since cycle 2; the text cured through three rounds; the two clauses the last named residues. The re-attack fires.
