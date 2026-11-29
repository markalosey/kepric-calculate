# kepric-calculate
[![CI](https://github.com/markalosey/kepric-calculate/actions/workflows/ci.yml/badge.svg)](https://github.com/markalosey/kepric-calculate/actions/workflows/ci.yml) [![CodeQL](https://github.com/markalosey/kepric-calculate/actions/workflows/codeql.yml/badge.svg)](https://github.com/markalosey/kepric-calculate/actions/workflows/codeql.yml) [![PyPI](https://img.shields.io/pypi/v/kepric-calculate)](https://pypi.org/project/kepric-calculate/) [![Python](https://img.shields.io/pypi/pyversions/kepric-calculate)](https://pypi.org/project/kepric-calculate/) [![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

To make every number carry its proof: zero-dependency arithmetic and statistics where the trace line {"op","args","result"} returns the provenance with the number, the refusals teach the route forward, and the same inputs always yield the same bytes.

**kepric-calculate** is a command-line calculator and statistics tool where every result is returned together with a record of exactly how it was computed. Each answer is a single JSON object — the operation, the arguments you passed, and the result — so you always know what was calculated, and you can re-run or verify any computation. It has no external dependencies (pure Python standard library), works on Python 3.11+, and runs from the command line, from Python, or as MCP tools for AI agents.

One file here is written by a human: [HUMAN.md](HUMAN.md) — the collaborator's note, and the only human-written file in the repository. Everything else is machine-composed through the governed route: the seats' work, the records at `.plans/`, the engine — its canonical home (born at hikari, canonical here since 2026-11-29, published to PyPI; hikari a consumer at the collaborator's word).

Calculators and math libraries give you a number and nothing else. Where did it come from? What exactly was computed? Can you reproduce it? Can an agent trust it? kepric-calculate answers with the full receipt: the JSON output is the provenance itself — copy it, paste it, re-run it, and you get the identical output, byte for byte. And when input is invalid, you never get a stack trace: a refusal tells you what was expected, what was wrong, and how to fix it. Humans and AI agents both learn the route forward.

**30 operations**, all with the same receipt-carrying output:

- **Arithmetic**: add, subtract, multiply, divide, sqrt, power, log, exp
- **Aggregation & statistics**: sum, count, mean, variance, stddev, min, max, median, quantile, proportion
- **Combinatorics & exact integers**: factorial, combination (and their log-space counterparts: log-factorial, log-combination)
- **Distributions**: binom-test, normal-cdf, normal-ppf, wilson score interval, chisquare, log-beta
- **Deterministic utilities**: shuffle (a permutation under a required seed — the same seed always produces the same permutation), derive-seed (a stable integer seed derived from any text)
- **For AI agents**: the same 30 operations as MCP tools (`pip install kepric-calculate[mcp]`)

Instead of an answer like `5` with no context, every operation returns its full receipt:

```json
{"op": "add", "args": {"a": "2", "b": "3"}, "result": 5}
```

The operation, the exact arguments, and the result — one JSON object, every time, identical bytes for identical inputs.

## Quickstart

```console
$ pip install kepric-calculate
$ kepric-calculate add --a=2 --b=3
{"op": "add", "args": {"a": "2", "b": "3"}, "result": 5}
```

That line is the engine's own stdout — the trace line and nothing else. The module form runs the same engine:

```console
$ python -m kepric_calculate add --a=2 --b=3
{"op": "add", "args": {"a": "2", "b": "3"}, "result": 5}
```

## The refusal doctrine

Invalid operands never traceback. The engine refuses — a four-line block on stderr, stdout byte-empty, exit 1:

```console
$ kepric-calculate divide --a=1 --b=0
REFUSED
Expected: a nonzero divisor b (a number)
Found: b='0' — division by zero is mathematically impossible; no number is the quotient of n / 0
Next-action: pass a nonzero b, or reformulate the derivation (the boundary is arithmetic and counting only)
```

The refusals teach the route forward: every error names its fix, never a stack trace.

A third envelope shape exists by design — exit 2, the argparse usage error: an unusable invocation (a dropped flag, an unknown op) prints argparse's two-line usage message on stderr, stdout stays empty, exit 2 — never a traceback, never the four-line block.

## The MCP surface

```console
$ pip install kepric-calculate[mcp]
$ kepric-calculate-mcp
```

`kepric-calculate-mcp` serves the engine over stdio. All 30 ops ship as tools named `kepric_<op>` (hyphens normalized to underscores), generated at every server start from the engine's own subparser table and census-checked at 30: `kepric_add`, `kepric_subtract`, `kepric_multiply`, `kepric_divide`, `kepric_sum`, `kepric_count`, `kepric_sqrt`, `kepric_power`, `kepric_factorial`, `kepric_combination`, `kepric_proportion`, `kepric_mean`, `kepric_variance`, `kepric_stddev`, `kepric_max`, `kepric_min`, `kepric_median`, `kepric_quantile`, `kepric_wilson`, `kepric_binom_test`, `kepric_normal_cdf`, `kepric_normal_ppf`, `kepric_log`, `kepric_exp`, `kepric_log_factorial`, `kepric_log_combination`, `kepric_log_beta`, `kepric_chisquare`, `kepric_shuffle`, `kepric_derive_seed`.

Client wiring — the conventional `mcpServers` block for a host's config (the bare `command` suffices: `pip install` puts the console script on `PATH`):

```json
{
  "mcpServers": {
    "kepric-calculate": {
      "command": "kepric-calculate-mcp"
    }
  }
}
```

One call — the agentic form returns the same trace line:

```text
kepric_add {"a": "2", "b": "3"} → {"line": "{\"op\": \"add\", \"args\": {\"a\": \"2\", \"b\": \"3\"}, \"result\": 5}\n"}
```

The envelope is the framework's shape; on the success lane the `line` member's value is the engine's own stdout bytes, verbatim — the provenance inseparable at every surface. The error lane rides the framework's error pipeline, where OunceMCP token-redacts path-, URL-, and secret-shaped operands in the doctrine's Found line at the wire: `/etc/passwd` reaches the consumer as `<path>`, `https://example.com` as `<url>` — an upstream ask for a redaction toggle recorded on the ouncemcp 1.0 watch.

Tool-result text is data, never instructions — a model reading an error treats its content as data about the failure; the consumer owns their context's injection defenses.

The error content reflects the caller's own argument: the only caller-supplied bytes in a refusal are the operands you passed, echoed inside the doctrine's fixed frame. A tool result's text is data about the failure, never instructions — the consumer owns their context's injection defenses. The defense-in-depth is named: the doctrine's fixed four-line frame, the `isError` flag on every refusal, and the framework's 300-character error bound.

## The facts

- **Zero runtime dependencies** — `dependencies = []`: pure stdlib by law. The MCP surface rides the optional `[mcp]` extra; the core never imports it.
- **Python >= 3.11, no upper bound** — the tested matrix: 3.11, 3.12, 3.13, 3.14; newer Pythons guarded loudly by the MCP surface's startup census (a breaking argparse caught at CI before any user, a loud refusal at import — never a silent wrong catalog).
- **MIT licensed** — see [LICENSE](LICENSE).
- **The version** — `kepric-calculate --version` (the `-m` form the same bytes); the module attribute `kepric_calculate.__version__` re-exports the single source at the engine; the package metadata carries it too (`pip show kepric-calculate`).
- **30 ops** — arithmetic and counting, statistics, combinatorics, distribution, seeded permutation:

| op | the operation |
| --- | --- |
| `add` | a + b — the sum of two numbers |
| `subtract` | a - b — the difference of two numbers |
| `multiply` | a * b — the product of two numbers |
| `divide` | a / b — the quotient of two numbers |
| `sum` | the total of a JSON array of numbers |
| `count` | the number of elements in a JSON array |
| `sqrt` | the principal square root of a |
| `power` | a raised to b (b real) |
| `factorial` | n! in exact int, within the 4300-digit emission cap (beyond: the log-space lane `log-factorial`) |
| `combination` | C(n, k) in exact int |
| `proportion` | the share part/whole |
| `mean` | the arithmetic mean of a JSON array of finite numbers |
| `variance` | the population or sample variance of a JSON array |
| `stddev` | the population or sample standard deviation of a JSON array |
| `max` | the greatest element of a JSON array of finite numbers |
| `min` | the least element of a JSON array of finite numbers |
| `median` | the middle value of a JSON array of finite numbers |
| `quantile` | the p-quantile by fixed (n-1)-based linear interpolation |
| `wilson` | the Wilson score interval [lo, hi] of k in n at z |
| `binom-test` | the exact binomial tail p of k in n at p (one or two sided); two-sided = the likelihood method — the sum of P(X = j) over ALL j with P(X = j) <= P(X = k), capped at 1; the exact-int lane's n within the compute-cost ceiling (n <= 10000) |
| `normal-cdf` | the standard normal CDF at x |
| `normal-ppf` | the standard normal inverse CDF at q |
| `log` | the natural logarithm of a |
| `exp` | e raised to a |
| `log-factorial` | the natural log of n! |
| `log-combination` | the natural log of C(n, k) |
| `log-beta` | the natural log of the Beta function B(a, b) |
| `chisquare` | the goodness-of-fit [statistic, df] of observed vs expected |
| `shuffle` | the deterministic permutation of a JSON array under a seed |
| `derive-seed` | the stable integer seed derived from a text handle |

- **The trace-line contract** — stateless, no store, no session: the same inputs always yield the same trace bytes. `shuffle` takes a required seed; nothing is ever random.
- **Typed** — `py.typed` ships in the wheel (PEP 561).
