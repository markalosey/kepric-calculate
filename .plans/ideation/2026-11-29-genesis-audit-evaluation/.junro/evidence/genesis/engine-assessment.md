# THE GOOGLE GENESIS ASSESSMENT — ENGINE.PY (document one)

<!-- The collaborator's hand, 2026-11-29. RECORDED VERBATIM — the claim source's own bytes; the effort's evaluations ride the lenses and the dispositions, never edits to this corpus. -->

## 2. Confirmed Bugs, Mathematical Flaws & Broken Promises

### A. Statistical Bug in Two-Sided binom-test

In _cmd_binom_test:

```python
upper = sum(math.comb(n, j) * p**j * (1 - p) ** (n - j) for j in range(k, n + 1))
...
lower = sum(math.comb(n, j) * p**j * (1 - p) ** (n - j) for j in range(0, k + 1))
return _emit("binom-test", args, min(1.0, 2 * min(upper, lower)))
```

Use code with caution.

• The Flaw: Standard exact two-sided binomial tests (e.g. scipy.stats.binomtest) sum all outcome probabilities P(X = j) ≤ P(X = k), or for symmetric doubling, require k to be on the appropriate side of the expected value np. Worse, at p == 0.5 when n is even and k = n/2, upper and lower both include the center term \({n \choose n/2}\), so 2 * min(upper, lower) / 2**n exceeds 1.0 and gets artificially clamped to 1.0—which happens to be right at the exact median, but for asymmetric p ≠ 0.5, doubling min(upper, lower) produces noticeably different p-values from standard statistical software.

• CPU DoS Vector in binom-test: Unlike factorial and combination, _cmd_binom_test has no pre-gate. Passing --k=0 --n=10000000 --p=0.5 --sided=one triggers a loop executing math.comb(10_000_000, j) ten million times, hanging the process.

### B. Double-Refusal Output Bug on stderr

In _parse_number:

```python
except ValueError as exc:
    _refuse(
        expected="a representable operand (within the 4300-digit integer-literal cap)", ...
    )
    return None
```

Use code with caution.

When an integer exceeds 4,300 digits, _parse_number calls _refuse(...) and returns None. Then the caller (_require_operands) sees None and calls _refuse_operand(...):

```python
a = _parse_number(str(args.a))
if a is None:
    _refuse_operand("a", str(args.a))
```

Use code with caution.

• The Flaw: Passing a 5,000-digit integer prints two consecutive REFUSED blocks (8 lines instead of the promised 4-line block) on stderr. The same double-refusal happens in _cmd_shuffle when _require_int fails and _cmd_shuffle calls _refuse a second time.

### C. Uncaught OverflowError in power Float Lane

In _cmd_power:

• _gate_power explicitly skips float operands (if not (isinstance(a, int) and isinstance(b, int)...)).

• While main() catches OverflowError, (-2.0) ** 0.5 is blocked, whereas (-1e200) ** 2 or (1e200) ** 2 triggers OverflowError caught at main()—returning a refusal message telling the user to "use log-factorial/log-combination" (an irrelevant error hint copied from the big-int handler).

• Meanwhile, (1e-200) ** 2 silently underflows to 0 (_coerce_result(0.0) -> 0) without warning.

### D. Standard IEEE 754 Binary Float Artifacts

• All non-integer arithmetic (add, subtract, multiply, divide, sum) uses standard Python float rather than decimal.Decimal.

• Running kepric-calculate add --a=0.1 --b=0.2 outputs "result": 0.30000000000000004. Furthermore, because _coerce_result converts result.is_integer() to int, add --a=1.0 --b=2.0 returns integer 3, whereas add --a=0.1 --b=2.0 returns float 0.30000000000000004—creating inconsistent output types depending on binary representation.

### E. Subtle Edge-Case Bugs

1. _gate_combination Overflow Fallback: If n is huge (e.g., n = 10³⁰⁸), math.lgamma(n + 1) raises OverflowError. The fallback checks if lo * (len(str(n)) - len(str(lo))) >= _EMISSION_CAP_DIGITS + 1:. When n = 10³⁰⁸ and k = 10³⁰⁷, len(str(n)) - len(str(lo)) is 1, which passes the gate and immediately crashes or hangs inside math.comb(n, k).

2. random.Random(seed) Platform Caveat: While Python's Mersenne Twister (random.Random(int)) is deterministic across runs in CPython 3.11+, the Python documentation explicitly notes that random seeding/generation algorithms are not guaranteed invariant across major Python versions—slightly softening the "same inputs always yield the same bytes" guarantee across Python 3.11–3.14.

3. JSON Memory DoS on _require_array: Passing a 500 MB JSON string of 1s to sum or shuffle has no input byte-length cap before json.loads(raw) allocates memory.

## Final Audit Verdict

| Area | Audited Rating | Summary |
|---|---|---|
| Security & Sandboxing | Strong | Pure stdlib, zero dynamic execution, safe for restricted agent environments. |
| DoS Protection | Moderate-High | Great pre-gates on factorial/power/combination, but missing pre-gates on binom-test and JSON array size. |
| Error Handling | Moderate-High | Never tracebacks, though double-refusal bugs violate the strict 4-line stderr spec on oversized ints and bad seeds. |
| Numerical Precision | Moderate | Relies on IEEE 754 float (unsuitable for exact financial decimal math) and uses an asymmetric doubling heuristic in binom-test. |
