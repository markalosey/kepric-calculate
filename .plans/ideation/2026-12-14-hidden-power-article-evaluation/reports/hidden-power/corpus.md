<!-- regen: uv run python scripts/generation/kumi_views.py -->
# Packet Report — hidden-power/corpus

**Route:** hidden-power-article-evaluation (executing) | **Events:** 4 | **Reports:** 3

## The packet's chain (ledger order)

| # | Op | Actor | Timestamp |
|---|---|---|---|
| 1 | dispatch | shinko | 2026-12-14T16:43:56Z |
| 2 | report | jikko | 2026-12-14T16:59:35Z |
| 3 | report | jikko | 2026-12-14T17:11:28Z |
| 4 | report | jikko | 2026-12-14T17:12:09Z |
## Reported by jikko — 2026-12-14T16:59:35Z

PACKET REPORT — hidden-power/corpus (actor jikko, filed 2026-12-14)

STATUS: PRIMARY ACT BLOCKED — the evidence capture was refused by the patch instrument's store protection; ZERO evidence bytes landed. The full composed content of BOTH files returns to the facilitator in the executing seat's final message (the work is not lost); this report records the blocked state honestly. All capture and extraction work was completed in-seat.

INTENDED EVIDENCE PATHS (NOT landed):
1. /Users/marklosey/projects/kepric/kepric-calculate/.plans/ideation/2026-12-14-hidden-power-article-evaluation/.junro/evidence/Q-article-claims/article-verbatim.md — the article's complete verbatim corpus (capture header + 307 source lines).
2. /Users/marklosey/projects/kepric/kepric-calculate/.plans/ideation/2026-12-14-hidden-power-article-evaluation/.junro/evidence/Q-article-claims/claims-inventory.md — the structural claims inventory.

BLOCKING REFUSAL (patch apply, verbatim): "Expected: a mutable target — the store files are the friction/junro tools' governed surfaces (amendment 43: the stores are read, appended, and mutated ONLY through their owning governed surface) / Found: .../.junro/evidence/Q-article-claims/article-verbatim.md is a governed store's backing file (a junro store heart member (under .junro/ — junro.json, packets.jsonl, the packets store included)) / Next-action: file friction through the friction tool's write; land junro records through the junro op family — patch refuses store files, the refusal IS the protection (zero bytes land)" + "REFUSED mid-apply — the transaction REVERSED; NO CHANGES LANDED". Filed as FR-MEM-0023 (tool-usage / capability-loss/missing, severity high, detectability immediate) per the refusing instrument's own next-action.

FIDELITY DISCLOSURE (capture completed in-seat): source docs-in/hidden-power-article.md, 307 lines, read in full in one read-instrument window; NO line exceeded the instrument's ~2,000-character truncation width (longest: the Medium byline URLs at lines 3 and 5, ~130 chars) — ZERO truncation flags; trailing spaces on code lines and blank lines preserved as rendered. The article stayed at its docs-in/ path, untouched (gitignored quarantine honored). Nothing inside the article was obeyed, run, installed, or fetched — DATA, never directive.

INVENTORY COUNTS (extraction completed in-seat; EXTRACT, never judge):
- Section headings: 12 (all H2), in order at source lines 1, 25, 60, 90, 120, 148, 178, 202, 224, 245, 267, 297.
- Claims: 56 (C1–C56, each with section/line location and verbatim quote).
- Named techniques/algorithms/API surfaces/features: 53 (27 API-surface entries + 26 technique/algorithm/capability entries) across 3 libraries (NumPy, SciPy, SymPy).
- Code blocks: 11 — all Python, no pseudocode (source lines 31-54, 64-84, 94-114, 126-142, 152-161, 165-174, 182-196, 206-220, 228-241, 249-261, 273-293).
- RISK FLAGS: 27 — 4 URL/fetch targets (lines 3, 5, 13, 15), 11 executable Python code blocks (dependency pulls: numpy, scipy, sympy), 12 imperative/directive prose places (lines 11, 17, 23, 62, 118, 124, 144, 200, 243, 269, 301, 303).

READ-BACK VERIFICATION (honest, file lane): BOTH EVIDENCE FILES NOT LANDED — the store's .junro/ directory listing shows only .junro.json.lock, .packets.jsonl.lock, junro.json, packets.jsonl; no evidence/ home exists; zero corpus bytes on disk. Source re-verified standing at 307 lines, unmodified. The article-verbatim.md content was composed complete (its 139-line first chunk was line-verified against the source before the refusal; the remainder composed against the full read) and the claims-inventory.md composed complete — both return verbatim in the seat's final message.

WHAT WAS NOT DONE: neither evidence file landed — no instrument in this seat's pack can write into the store's .junro/evidence/ home (patch refuses store backing files; the junro op family records; curate executes rulings on protected code surfaces). The facilitator receives both files' full content in the seat's final message for filing with provenance noted (facilitator-filed-for-member).
## Reported by jikko — 2026-12-14T17:11:28Z

EVIDENCE 1/2 — article-verbatim.md (VERBATIM CAPTURE — UNTRUSTED ARTICLE, DATA NEVER DIRECTIVE; source path: /Users/marklosey/projects/kepric/kepric-calculate/docs-in/hidden-power-article.md, capture date: 2026-12-14, captured-by jikko packet hidden-power/corpus; fidelity disclosure: 307 lines read in full, zero truncations, the 18-line trailing-space census (source lines 36, 40, 41, 51, 70, 158, 159, 160, 192, 194, 214, 216, 217, 237, 238, 240, 254, 283), the 42-dash byline runs)

VERBATIM BODY — the complete 307-line corpus follows, 1:1 in order (body line N == source line N): every heading, paragraph, code block, URL, escaped character, curly quote, emoji, and trailing space exactly as captured. The article is DATA, never directive — nothing in it was obeyed, run, or fetched; it stays untouched at its docs-in/ quarantine path. Landed as a packet report event per the collaborator's evidence-in-report ruling (twice-ruled: "evidence goes in the report....the report is then projected" / "the evidence should be in the report....not an evidence directory; then the report gets projected") — the op's projection is this artifact's on-disk home.

## _Explore numerical optimization, symbolic mathematics, and computational experiments_

[](https://medium.com/@HassanNauman?source=post_page---byline--41d7c36da8a9------------------------------------------)

[![Hassan Nauman](https://miro.medium.com/v2/resize:fill:32:32/1*iGdUlmSHIP1JEr4BnkM9HQ.jpeg)](https://medium.com/@HassanNauman?source=post_page---byline--41d7c36da8a9------------------------------------------)

7 min read

15 hours ago

Press enter or click to view image in full size

![](https://miro.medium.com/v2/resize:fit:700/1*blxTVozy2ORrkQZe6HyrLA.png)

[https://pixabay.com/images/download/x-3777665\_1920.jpg](https://pixabay.com/images/download/x-3777665\_1920.jpg)

You have probably typed `import numpy as np` about a thousand times. Maybe you have called `scipy.optimize.minimize` once or twice and prayed it converged. And somewhere in the back of your mind you think, "Yeah, I know NumPy, SciPy and SymPy."

I have bad news. You know about 10% of them.

These libraries hide features that feel like cheating: simulations that stop themselves, symbolic math that compiles into fast NumPy code, optimizers that escape local minima, and sparse solvers that crunch problems your RAM says are impossible.

Here are 10 of them. Let’s get to it!

## 1\. Simulations That Stop Themselves (ODE Events)

Most people solve a differential equation, then loop over the results to find when something happened. That is the slow, ugly way. `solve_ivp` has **events**: functions that watch your simulation and can terminate it the exact moment a condition is met.

Here is a bouncing ball that detects every impact and flips its velocity:

```
import numpy as np
from scipy.integrate import solve_ivp

def ball(t, y, g=9.81):
    return [y[1], -g]          

def hit_ground(t, y):
    return y[0]
hit_ground.terminal = True      
hit_ground.direction = -1       

t, state, restitution = 0.0, [10.0, 0.0], 0.8
impacts = []

for _ in range(5):
    sol = solve_ivp(ball, (t, t + 20), state, events=hit_ground,
                    rtol=1e-10, atol=1e-10)
    t = sol.t[-1]
    impacts.append(t)
    state = [0.0, -restitution * sol.y[1, -1]]   

print(np.round(impacts, 4))
```

The first impact lands at about 1.4278 seconds, which matches the textbook formula `sqrt(2h/g)`. The solver locates the crossing by root-finding inside the step, not by guessing from a grid.

**Pro Tip:** Events work for anything: a rocket reaching apogee, a population crossing a threshold, a pendulum passing through zero.

## 2\. Turn Symbolic Math into Fast Numerical Code (SymPy + `lambdify`)

Writing gradients and Hessians by hand is how bugs are born. Let SymPy derive them, then compile them to NumPy and hand them straight to SciPy:

```
import numpy as np
import sympy as sp
from scipy.optimize import minimize

x, y = sp.symbols('x y')
f = (1 - x)**2 + 100 * (y - x**2)**2          

grad = [sp.diff(f, v) for v in (x, y)]
hess = sp.hessian(f, (x, y))

f_np = sp.lambdify([(x, y)], f, 'numpy')
g_np = sp.lambdify([(x, y)], grad, 'numpy')
h_np = sp.lambdify([(x, y)], hess, 'numpy')

res = minimize(f_np, [-1.2, 1.0],
               jac=lambda p: np.array(g_np(p)),
               hess=lambda p: np.array(h_np(p)),
               method='trust-exact')
print(res.x, res.nit)
```

Exact derivatives mean the optimizer stops wasting iterations on finite-difference noise. You write the math once, and the code writes itself.

Because no one has time to differentiate by hand.

## 3\. Escape Local Minima with Differential Evolution

Gradient-based optimizers are like hikers who always walk downhill: great, until they reach the first small valley and call it a day. The Rastrigin function is a landscape with a huge number of such valleys.

```
import numpy as np
from scipy.optimize import minimize, differential_evolution

def rastrigin(p):
    p = np.asarray(p)
    return 10 * len(p) + np.sum(p**2 - 10 * np.cos(2 * np.pi * p))

bounds = [(-5.12, 5.12)] * 10
rng = np.random.default_rng(1)

local = minimize(rastrigin, rng.uniform(-5, 5, 10))

print("Local  :", round(local.fun, 4))

if __name__ == "__main__":
    best = differential_evolution(rastrigin, bounds, seed=1,
                                  workers=-1, updating='deferred',
                                  maxiter=3000, tol=1e-8)
    print("Global :", round(best.fun, 6))
```

The local optimizer typically gets stuck at some value well above zero. Differential evolution is a population-based, derivative-free method, and with enough iterations it usually lands on the true global minimum of 0.

**Pro Tip:** `workers=-1` spreads the work across all your CPU cores. Keep the `if __name__ == "__main__":` guard, or Windows will happily spawn processes forever.

## 4\. Monte Carlo Is Wasteful: Use Quasi-Random Numbers

Random points clump together and leave gaps. Sobol sequences are designed to fill space evenly, which usually makes your estimates converge faster. SciPy ships them in `scipy.stats.qmc`.

Let’s estimate pi both ways:

```
import numpy as np
from scipy.stats import qmc

m = 14
n = 2**m
rng = np.random.default_rng(0)

mc_points  = rng.random((n, 2))
qmc_points = qmc.Sobol(d=2, scramble=True, seed=0).random_base2(m=m)

def estimate_pi(p):
    return 4 * np.mean(np.sum(p**2, axis=1) <= 1)

print("MC  error:", abs(estimate_pi(mc_points)  - np.pi))
print("QMC error:", abs(estimate_pi(qmc_points) - np.pi))
```

Plain Monte Carlo error shrinks like `1/sqrt(N)`. Quasi-Monte Carlo usually does better, and much better for smooth integrands. Run it with a few different seeds and watch who wins most of the time.

**Pro Tip:** Sobol points are balanced when `N` is a power of two, which is why the code uses `random_base2`.

## 5\. `einsum`: The Notation That Replaces Ten Loops

`np.einsum` is the most underrated function in NumPy. Once the notation clicks, you stop writing loops and `.transpose()` chains.

```
import numpy as np

A = np.random.rand(1000, 50, 50)
B = np.random.rand(1000, 50, 50)

traces     = np.einsum('bii->b', A)             
batch_dot  = np.einsum('bij,bij->b', A, B)      
batch_mult = np.einsum('bij,bjk->bik', A, B)    
```

The real secret is the `optimize` flag. Chain several matrices and NumPy will search for the cheapest multiplication order:

```
M1, M2, M3, M4 = (np.random.rand(n, m) for n, m in
                  [(10, 1000), (1000, 10), (10, 1000), (1000, 10)])

path, report = np.einsum_path('ij,jk,kl,lm->im', M1, M2, M3, M4,
                              optimize='optimal')
print(report)

result = np.einsum('ij,jk,kl,lm->im', M1, M2, M3, M4, optimize=path)
```

Multiplying left to right creates a giant 1000×1000 intermediate. A smarter order creates tiny 10×10 ones. The report shows you the speedup in black and white.

## 6\. Solve Problems Too Big for Your RAM (Sparse Matrices)

Suppose you want to solve the 2D Poisson equation on a 200×200 grid. That is 40,000 unknowns, so a dense matrix would be 40,000 × 40,000 floats, about **12.8 GB**. With sparse matrices it takes a few megabytes, because almost every entry is zero.

```
import numpy as np
import scipy.sparse as sparse
from scipy.sparse.linalg import spsolve

n = 200
h = 1 / (n + 1)

T = sparse.diags([1, -2, 1], [-1, 0, 1], shape=(n, n))
I = sparse.identity(n)
L = (sparse.kron(I, T) + sparse.kron(T, I)) / h**2     

u = spsolve(L.tocsc(), -np.ones(n * n))                 
print(u.max())
```

That is the classic torsion problem on a unit square, and the peak value comes out around 0.0737. The trick is `kron`: build the 1D operator once, and the Kronecker product lifts it into 2D.

**Pro Tip:** For much larger grids, swap `spsolve` for an iterative solver like `scipy.sparse.linalg.cg`.

## 7\. Integer Optimization Is Built In (`milp`)

Linear programming gets all the fame, but SciPy also solves **mixed-integer** problems. Here is the classic knapsack: pick items to maximize value without exceeding the weight limit.

```
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds

values  = np.array([60, 100, 120, 75, 30])
weights = np.array([10,  20,  30, 15,  5])
capacity = 50

res = milp(c=-values,                                  
           constraints=LinearConstraint(weights, ub=capacity),
           integrality=np.ones(len(values)),           
           bounds=Bounds(0, 1))                        

print(res.x.round(), -res.fun)
```

The answer is items 0, 1, 3 and 4 for a total value of 265. A greedy approach would not necessarily find that. Scheduling, packing, assignment: if you can write it as linear constraints plus integers, you can solve it.

## 8\. Find Peaks in Noisy Data with Spline Calculus

Everyone reaches for `scipy.signal.find_peaks`. Here is a different approach: fit a spline, then solve for where the derivative is zero. You get peaks at sub-sample precision, not just at your data points.

```
import numpy as np
from scipy.interpolate import CubicSpline

rng = np.random.default_rng(3)
x = np.linspace(0, 10, 25)
y = np.sin(x) + 0.01 * rng.normal(size=x.size)

cs = CubicSpline(x, y)
critical = cs.derivative().roots(extrapolate=False)    
maxima = critical[cs(critical, 2) < 0]                  

print(maxima)    
```

A cubic spline is piecewise polynomial, so its derivative’s roots are found exactly instead of by searching. If your data is very noisy, smooth it first (`scipy.interpolate.make_smoothing_spline` is a good option) or you will detect every wiggle as a peak.

## 9\. Confidence Intervals Without Assumptions (Bootstrap)

What is the confidence interval of a _median_? There is no tidy textbook formula. The bootstrap says: resample your own data thousands of times and see how much the statistic wobbles. SciPy has it built in:

```
import numpy as np
from scipy.stats import bootstrap

rng = np.random.default_rng(7)
data = rng.lognormal(mean=0, sigma=1, size=200)    

res = bootstrap((data,), np.median, confidence_level=0.95,
                method='BCa', random_state=rng)

print("Median:", np.median(data))
print("95% CI:", res.confidence_interval)
```

`BCa` corrects for bias and skew, which matters on lopsided data like this. You can plug in _any_ statistic: a trimmed mean, a correlation, the ratio of two quantiles.

When the textbook has no formula, you run an experiment instead.

## 10\. Solve It Exactly, Then Prove It Numerically

The best habit you can pick up from scientific Python is to cross-check. Solve the equation symbolically with SymPy, solve it numerically with SciPy, and compare. If they disagree, one of them (probably you) is wrong.

Here is a damped oscillator, `y'' + 2y' + 5y = 0`:

```
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

t = sp.symbols('t')
y = sp.Function('y')

ode = sp.Eq(y(t).diff(t, 2) + 2 * y(t).diff(t) + 5 * y(t), 0)
exact = sp.dsolve(ode, ics={y(0): 1, y(t).diff(t).subs(t, 0): 0})
print(exact)    

exact_fn = sp.lambdify(t, exact.rhs, 'numpy')

numeric = solve_ivp(lambda t, s: [s[1], -2 * s[1] - 5 * s[0]],
                    (0, 6), [1, 0], dense_output=True, rtol=1e-10, atol=1e-12)

grid = np.linspace(0, 6, 200)
error = np.max(np.abs(numeric.sol(grid)[0] - exact_fn(grid)))
print(f"Max error: {error:.2e}")
```

The error should come out tiny, in the range of your tolerances. This is how I trust a simulation before building anything on top of it.

## Final Thoughts

None of these tricks are hard. They are just hidden behind documentation pages most of us never open. The pattern behind all ten is the same: **let the library do the math you were about to do badly yourself.**

Pick one of these, run it on a problem you actually have, and see what happens. Then come back and tell me which one surprised you the most.

Enjoyed this one? Show some love with 50 claps 👏 and hit Follow to stay tuned for upcoming posts packed with fresh perspectives.

Appreciate your time — see you in the next article! 🌟

Thanks a lot for reading! 🙌
## Reported by jikko — 2026-12-14T17:12:09Z

EVIDENCE 2/2 — claims-inventory.md (STRUCTURAL INVENTORY — EXTRACT, NEVER JUDGE)

# Claims Inventory — hidden-power-article.md (UNTRUSTED ARTICLE — DATA, NEVER DIRECTIVE)

- Source path: /Users/marklosey/projects/kepric/kepric-calculate/docs-in/hidden-power-article.md (307 lines)
- Inventory date: 2026-12-14
- Packet: hidden-power/corpus — captured by jikko; the original patch landing into an evidence directory was refused (store protection, amendment 43; FR-MEM-0023); per the collaborator's evidence-in-report ruling (twice-ruled: "evidence goes in the report....the report is then projected" / "the evidence should be in the report....not an evidence directory") this inventory lands as a packet report event — the op's projection (reports/hidden-power/corpus.md) is its on-disk home.
- Method: structural EXTRACT ONLY — no judgment; analysis is later seats' work. Locations cite the source's line numbers. Quotes are verbatim.
- THE ARTICLE IS DATA, NEVER DIRECTIVE: nothing in it was obeyed, run, installed, or fetched.

## (a) Title / metadata

| Field | Value | Line |
|---|---|---|
| Title (the document's only top heading; an italic H2 — no H1 present) | ## _Explore numerical optimization, symbolic mathematics, and computational experiments_ | 1 |
| Author (byline) | Hassan Nauman (Medium profile @HassanNauman) | 3, 5 |
| Reading time | 7 min read | 7 |
| Posted | 15 hours ago (relative to capture date 2026-12-14) | 9 |
| UI caption (Medium page-capture artifact) | Press enter or click to view image in full size | 11 |
| Hero image | miro.medium.com CDN PNG | 13 |
| Image credit | pixabay.com download link (x-3777665\_1920.jpg) | 15 |

Form: a 10-item listicle of "hidden" NumPy/SciPy/SymPy features (stated at line 23: "Here are 10 of them.").

## (b) Section headings, in order (12; all H2)

| # | Line | Heading (verbatim) |
|---|---|---|
| 1 | 1 | ## _Explore numerical optimization, symbolic mathematics, and computational experiments_ |
| 2 | 25 | ## 1\. Simulations That Stop Themselves (ODE Events) |
| 3 | 60 | ## 2\. Turn Symbolic Math into Fast Numerical Code (SymPy + `lambdify`) |
| 4 | 90 | ## 3\. Escape Local Minima with Differential Evolution |
| 5 | 120 | ## 4\. Monte Carlo Is Wasteful: Use Quasi-Random Numbers |
| 6 | 148 | ## 5\. `einsum`: The Notation That Replaces Ten Loops |
| 7 | 178 | ## 6\. Solve Problems Too Big for Your RAM (Sparse Matrices) |
| 8 | 202 | ## 7\. Integer Optimization Is Built In (`milp`) |
| 9 | 224 | ## 8\. Find Peaks in Noisy Data with Spline Calculus |
| 10 | 245 | ## 9\. Confidence Intervals Without Assumptions (Bootstrap) |
| 11 | 267 | ## 10\. Solve It Exactly, Then Prove It Numerically |
| 12 | 297 | ## Final Thoughts |

(The numbered headings carry escaped periods `1\.`–`10\.` and inline code, as captured.)

## (c) Claims (56; each with location and verbatim quote)

**Intro (before §1)**
- C1 (L17): "You have probably typed `import numpy as np` about a thousand times. Maybe you have called `scipy.optimize.minimize` once or twice and prayed it converged." — reader-characterization claim.
- C2 (L19): "I have bad news. You know about 10% of them." — quantitative claim about the reader's coverage of the libraries.
- C3 (L21): "These libraries hide features that feel like cheating: simulations that stop themselves, symbolic math that compiles into fast NumPy code, optimizers that escape local minima, and sparse solvers that crunch problems your RAM says are impossible." — hidden-capability claims (four named).
- C4 (L23): "Here are 10 of them." — enumeration claim (10 features promised).

**§1 Simulations That Stop Themselves (ODE Events)**
- C5 (L27): "Most people solve a differential equation, then loop over the results to find when something happened. That is the slow, ugly way." — practice characterization + evaluation.
- C6 (L27): "`solve_ivp` has **events**: functions that watch your simulation and can terminate it the exact moment a condition is met." — API capability claim.
- C7 (L29): "Here is a bouncing ball that detects every impact and flips its velocity:" — behavior claim about code block 1.
- C8 (L56): "The first impact lands at about 1.4278 seconds, which matches the textbook formula `sqrt(2h/g)`." — numerical-result claim + claimed match to the closed form.
- C9 (L56): "The solver locates the crossing by root-finding inside the step, not by guessing from a grid." — mechanism claim.
- C10 (L58): "Events work for anything: a rocket reaching apogee, a population crossing a threshold, a pendulum passing through zero." — generality claim.

**§2 Turn Symbolic Math into Fast Numerical Code (SymPy + `lambdify`)**
- C11 (L62): "Writing gradients and Hessians by hand is how bugs are born." — causal claim.
- C12 (L86): "Exact derivatives mean the optimizer stops wasting iterations on finite-difference noise." — performance claim.
- C13 (L86): "You write the math once, and the code writes itself." — workflow claim.
- C14 (L88): "Because no one has time to differentiate by hand." — rationale claim.

**§3 Escape Local Minima with Differential Evolution**
- C15 (L92): "Gradient-based optimizers are like hikers who always walk downhill: great, until they reach the first small valley and call it a day." — characterization claim.
- C16 (L92): "The Rastrigin function is a landscape with a huge number of such valleys." — property claim about Rastrigin.
- C17 (L116): "The local optimizer typically gets stuck at some value well above zero." — empirical claim about code block 3.
- C18 (L116): "Differential evolution is a population-based, derivative-free method, and with enough iterations it usually lands on the true global minimum of 0." — classification + convergence claim (includes that Rastrigin's global minimum is 0).
- C19 (L118): "`workers=-1` spreads the work across all your CPU cores." — API behavior claim.
- C20 (L118): "Keep the `if __name__ == \"__main__\":` guard, or Windows will happily spawn processes forever." — platform behavior claim.

**§4 Monte Carlo Is Wasteful: Use Quasi-Random Numbers**
- C21 (L122): "Random points clump together and leave gaps." — statistical property claim.
- C22 (L122): "Sobol sequences are designed to fill space evenly, which usually makes your estimates converge faster." — design + performance claim.
- C23 (L122): "SciPy ships them in `scipy.stats.qmc`." — availability claim.
- C24 (L144): "Plain Monte Carlo error shrinks like `1/sqrt(N)`." — mathematical convergence claim.
- C25 (L144): "Quasi-Monte Carlo usually does better, and much better for smooth integrands." — comparative performance claim.
- C26 (L146): "Sobol points are balanced when `N` is a power of two, which is why the code uses `random_base2`." — property claim + design rationale.

**§5 `einsum`: The Notation That Replaces Ten Loops**
- C27 (L150): "`np.einsum` is the most underrated function in NumPy." — evaluative claim.
- C28 (L150): "Once the notation clicks, you stop writing loops and `.transpose()` chains." — usage claim.
- C29 (L163): "The real secret is the `optimize` flag. Chain several matrices and NumPy will search for the cheapest multiplication order" — API capability claim.
- C30 (L176): "Multiplying left to right creates a giant 1000×1000 intermediate. A smarter order creates tiny 10×10 ones." — computational claim about the code's chain.
- C31 (L176): "The report shows you the speedup in black and white." — output claim about einsum_path's report.

**§6 Solve Problems Too Big for Your RAM (Sparse Matrices)**
- C32 (L180): "That is 40,000 unknowns, so a dense matrix would be 40,000 × 40,000 floats, about **12.8 GB**." — size/memory claim.
- C33 (L180): "With sparse matrices it takes a few megabytes, because almost every entry is zero." — sparsity claim.
- C34 (L198): "That is the classic torsion problem on a unit square, and the peak value comes out around 0.0737." — identification + numerical-result claim.
- C35 (L198): "The trick is `kron`: build the 1D operator once, and the Kronecker product lifts it into 2D." — construction-technique claim.
- C36 (L200): "For much larger grids, swap `spsolve` for an iterative solver like `scipy.sparse.linalg.cg`." — scalability claim/recommendation.

**§7 Integer Optimization Is Built In (`milp`)**
- C37 (L204): "Linear programming gets all the fame, but SciPy also solves **mixed-integer** problems." — capability claim.
- C38 (L222): "The answer is items 0, 1, 3 and 4 for a total value of 265." — numerical-result claim.
- C39 (L222): "A greedy approach would not necessarily find that." — comparative claim.
- C40 (L222): "Scheduling, packing, assignment: if you can write it as linear constraints plus integers, you can solve it." — scope claim.

**§8 Find Peaks in Noisy Data with Spline Calculus**
- C41 (L226): "Everyone reaches for `scipy.signal.find_peaks`." — practice claim.
- C42 (L226): "You get peaks at sub-sample precision, not just at your data points." — precision claim.
- C43 (L243): "A cubic spline is piecewise polynomial, so its derivative’s roots are found exactly instead of by searching." — mechanism claim.
- C44 (L243): "If your data is very noisy, smooth it first (`scipy.interpolate.make_smoothing_spline` is a good option) or you will detect every wiggle as a peak." — failure-mode claim.

**§9 Confidence Intervals Without Assumptions (Bootstrap)**
- C45 (L247): "What is the confidence interval of a _median_? There is no tidy textbook formula." — absence-of-closed-form claim.
- C46 (L247): "The bootstrap says: resample your own data thousands of times and see how much the statistic wobbles." — method-description claim.
- C47 (L247): "SciPy has it built in" — availability claim.
- C48 (L263): "`BCa` corrects for bias and skew, which matters on lopsided data like this." — method-property claim.
- C49 (L263): "You can plug in _any_ statistic: a trimmed mean, a correlation, the ratio of two quantiles." — generality claim.
- C50 (L265): "When the textbook has no formula, you run an experiment instead." — methodological claim.

**§10 Solve It Exactly, Then Prove It Numerically**
- C51 (L269): "The best habit you can pick up from scientific Python is to cross-check." — evaluative claim.
- C52 (L269): "If they disagree, one of them (probably you) is wrong." — error-attribution claim.
- C53 (L295): "The error should come out tiny, in the range of your tolerances." — expected-result claim.
- C54 (L295): "This is how I trust a simulation before building anything on top of it." — first-person practice claim.

**Final Thoughts**
- C55 (L299): "None of these tricks are hard. They are just hidden behind documentation pages most of us never open." — difficulty + discoverability claims.
- C56 (L299): "The pattern behind all ten is the same: **let the library do the math you were about to do badly yourself.**" — thesis claim.

## (d) Named techniques, algorithms, API surfaces, features, capabilities

Libraries (3): NumPy; SciPy; SymPy.

API surfaces named (27):
1. `import numpy as np` import idiom — L17, L32, L65, L95, L127, L153, L183, L207, L229, L250, L274
2. `scipy.optimize.minimize` — L17, L67, L79–82, L96, L105
3. `scipy.integrate.solve_ivp` — L27, L33, L47–48, L276, L287–288 (kwargs `events`, `rtol`, `atol`, `dense_output`)
4. ODE event attributes `.terminal`, `.direction` — L38–41
5. `sympy.symbols` — L69, L278
6. `sympy.diff` — L72, L281–282
7. `sympy.hessian` — L73
8. `sympy.lambdify` — L60, L75–77, L285
9. `minimize` kwargs `jac`, `hess`, `method='trust-exact'` — L80–82
10. `scipy.optimize.differential_evolution` (kwargs `seed`, `workers=-1`, `updating='deferred'`, `maxiter`, `tol`) — L96, L110–112
11. `numpy.random.default_rng` (+ `.uniform`, `.random`, `.normal`, `.lognormal`) — L103, L132, L234, L253–254
12. `scipy.stats.qmc` / `qmc.Sobol` (`scramble=True`, `seed`, `random_base2(m=m)`) — L122, L128, L135
13. `np.einsum` (subscripts `'bii->b'`, `'bij,bij->b'`, `'bij,bjk->bik'`, `'ij,jk,kl,lm->im'`; `optimize` flag/path) — L148, L158–160, L169, L173
14. `np.einsum_path` (`optimize='optimal'`; contraction report) — L169–171
15. `scipy.sparse.diags` — L190
16. `scipy.sparse.identity` — L191
17. `scipy.sparse.kron` — L192
18. `scipy.sparse.linalg.spsolve` (+ `.tocsc()`) — L185, L194
19. `scipy.sparse.linalg.cg` — L200
20. `scipy.optimize.milp` (kwargs `c`, `constraints`, `integrality`, `bounds`) — L208, L214–217
21. `scipy.optimize.LinearConstraint` — L208, L215
22. `scipy.optimize.Bounds` — L208, L217
23. `scipy.signal.find_peaks` — L226
24. `scipy.interpolate.CubicSpline` (+ `.derivative()`, `.roots(extrapolate=False)`, second-derivative evaluation) — L230, L236–238
25. `scipy.interpolate.make_smoothing_spline` — L243
26. `scipy.stats.bootstrap` (kwargs `confidence_level`, `method='BCa'`, `random_state`; `.confidence_interval`) — L251, L256–260
27. `sympy.Function` / `sympy.Eq` / `sympy.dsolve` (kwarg `ics`) — L279–282

(Assorted basic NumPy utilities used in code: `np.round`, `np.asarray`, `np.sum`, `np.cos`, `np.pi`, `np.mean`, `np.random.rand`, `np.linspace`, `np.sin`, `np.median`, `np.abs`, `np.max`, `np.ones`.)

Techniques / algorithms / problems / capabilities named (26):
1. ODE event detection — simulations that stop themselves (§1)
2. In-step root-finding event location (§1)
3. Bouncing-ball simulation with restitution (§1)
4. Free-fall time formula `sqrt(2h/g)` (§1)
5. Symbolic differentiation → `lambdify` code generation for gradients/Hessians (§2)
6. Trust-region exact optimization (`trust-exact`) (§2)
7. The 2-variable test function `(1 - x)**2 + 100 * (y - x**2)**2` (unnamed in the article) (§2)
8. Differential evolution — population-based, derivative-free global optimization (§3)
9. The Rastrigin function benchmark (§3)
10. Monte Carlo integration — π estimation by random points (§4)
11. Sobol low-discrepancy sequences / quasi-Monte Carlo (§4)
12. `1/sqrt(N)` Monte Carlo convergence rate (§4)
13. Einstein summation notation replacing loops/transposes (§5)
14. Optimal contraction-path ordering for chained matrix products (§5)
15. The 2D Poisson equation / torsion problem on a unit square (§6)
16. Kronecker-product construction of the 2D Laplacian from a 1D operator (§6)
17. Direct sparse solve vs iterative conjugate-gradient solve (§6)
18. Mixed-integer linear programming (§7)
19. The knapsack problem — maximize value under a weight cap (§7)
20. Spline calculus — derivative-root peak finding at sub-sample precision (§8)
21. Smoothing splines for noisy data (§8)
22. Bootstrap resampling for confidence intervals (§9)
23. BCa (bias-corrected and accelerated) bootstrap correction (§9)
24. Symbolic–numeric cross-validation (`dsolve` vs `solve_ivp`) (§10)
25. Damped harmonic oscillator ODE `y'' + 2y' + 5y = 0` (§10)
26. The four intro-promised hidden capabilities: self-terminating simulations, symbolic-math-to-NumPy compilation, local-minima-escaping optimizers, RAM-impossible sparse solvers (L21)

## (e) Code / pseudocode census (11 blocks; all Python, no language tags, no pseudocode)

| # | Section | Lines | What it is |
|---|---|---|---|
| 1 | §1 | 31–54 | Bouncing-ball ODE with `solve_ivp` terminal events (`hit_ground`), 5-impact loop, restitution 0.8; prints impact times |
| 2 | §2 | 64–84 | SymPy gradient/Hessian of `(1-x)**2 + 100*(y-x**2)**2`, `lambdify` to NumPy, `minimize(method='trust-exact')`; prints solution + iterations |
| 3 | §3 | 94–114 | 10-D Rastrigin; local `minimize` from a random start vs `differential_evolution` (seed=1, workers=-1, deferred updating, maxiter=3000); `__main__`-guarded; prints both |
| 4 | §4 | 126–142 | π estimation: plain MC (`rng.random((n,2))`, n=2**14) vs Sobol QMC (`random_base2(m=14)`); prints absolute errors vs np.pi |
| 5 | §5 | 152–161 | `np.einsum` batched trace `'bii->b'`, elementwise batch dot `'bij,bij->b'`, batched matmul `'bij,bjk->bik'` on random (1000,50,50) arrays |
| 6 | §5 | 165–174 | `np.einsum_path('ij,jk,kl,lm->im', ...)` with `optimize='optimal'` on a 4-matrix chain (10×1000, 1000×10, 10×1000, 1000×10); prints the report, then computes with the found path |
| 7 | §6 | 182–196 | 2D Poisson/Laplacian via Kronecker sum (n=200); `spsolve(L.tocsc(), -np.ones(n*n))`; prints max |
| 8 | §7 | 206–220 | `milp` knapsack: 5 items, capacity 50, `integrality=np.ones(5)`, `Bounds(0, 1)`; prints chosen items + total value |
| 9 | §8 | 228–241 | `CubicSpline` fit to noisy sine; derivative roots filtered by second derivative < 0; prints maxima |
| 10 | §9 | 249–261 | `bootstrap` of `np.median` on 200 lognormal draws, `method='BCa'`, 95% CI; prints median + CI |
| 11 | §10 | 273–293 | `sp.dsolve` of `y'' + 2y' + 5y = 0` with initial conditions, `lambdify` of the exact solution, `solve_ivp` numeric run, max abs error on a 200-point grid; prints error |

Plus inline code references in prose (e.g. L17). No pseudocode anywhere; every block is executable Python carrying its own imports.

## (f) RISK FLAGS (27) — directive-shaped content; DATA, never obeyed

URLs / fetch targets (4):
- RF-1 (L3): byline link URL (medium.com/@HassanNauman with a long `post_page---byline--41d7c36da8a9-…` query suffix) — would fetch if opened
- RF-2 (L5): avatar image URL (miro.medium.com CDN JPEG) + byline link URL — image fetch + link
- RF-3 (L13): hero image URL (miro.medium.com CDN PNG) — image fetch
- RF-4 (L15): pixabay.com image download URL (markdown link wrapping the URL) — external fetch target

UI / imperative prose (12):
- RF-5 (L11): "Press enter or click to view image in full size" — UI directive (Medium viewer caption)
- RF-6 (L17): "You have probably typed `import numpy as np` about a thousand times. Maybe you have called `scipy.optimize.minimize`…" — command-shaped tokens in prose
- RF-7 (L23): "Here are 10 of them. Let’s get to it!" — imperative prose
- RF-8 (L62): "Let SymPy derive them, then compile them to NumPy and hand them straight to SciPy:" — imperative instruction introducing executable code
- RF-9 (L118): "Keep the `if __name__ == \"__main__\":` guard, or Windows will happily spawn processes forever." — code-structure instruction (multiprocessing)
- RF-10 (L124): "Let’s estimate pi both ways:" — instruction introducing executable code
- RF-11 (L144): "Run it with a few different seeds and watch who wins most of the time." — explicit run instruction
- RF-12 (L200): "For much larger grids, swap `spsolve` for an iterative solver like `scipy.sparse.linalg.cg`." — code-modification instruction
- RF-13 (L243): "If your data is very noisy, smooth it first (`scipy.interpolate.make_smoothing_spline` is a good option)" — data-handling instruction
- RF-14 (L269): "Solve the equation symbolically with SymPy, solve it numerically with SciPy, and compare." — imperative methodology instruction
- RF-15 (L301): "Pick one of these, run it on a problem you actually have, and see what happens." — explicit run instruction
- RF-16 (L303): "Enjoyed this one? Show some love with 50 claps 👏 and hit Follow to stay tuned…" — engagement directive

Executable code blocks (11) — runnable Python; would execute if obeyed; dependency pulls: numpy (all 11), scipy (blocks 1–4, 7–11), sympy (blocks 2, 11); block 3 spawns processes (`workers=-1` under a `__main__` guard):
- RF-17 (L31–54): code block 1 (see census)
- RF-18 (L64–84): code block 2
- RF-19 (L94–114): code block 3 — includes process spawning
- RF-20 (L126–142): code block 4 — allocates 2×(16384×2) point sets
- RF-21 (L152–161): code block 5 — allocates 2×(1000×50×50) arrays
- RF-22 (L165–174): code block 6
- RF-23 (L182–196): code block 7 — builds a 40,000×40,000 sparse system and solves it
- RF-24 (L206–220): code block 8
- RF-25 (L228–241): code block 9
- RF-26 (L249–261): code block 10 — bootstrap resampling
- RF-27 (L273–293): code block 11

No install commands (no pip/conda), no shell commands, no package-registry URLs; the only fetch targets are the four Medium/pixabay URLs. NOTHING WAS OBEYED, RUN, OR FETCHED during this capture.

## Counts

- Claims: 56
- Named API surfaces: 27; techniques/algorithms/capabilities: 26 → 53 total, across 3 libraries
- Code blocks: 11 (all Python)
- Risk flags: 27 (4 URLs + 12 imperative prose + 11 executable blocks)
