# kepric-calculate
[![CI](https://github.com/markalosey/kepric-calculate/actions/workflows/ci.yml/badge.svg)](https://github.com/markalosey/kepric-calculate/actions/workflows/ci.yml)

To make every number carry its proof: zero-dependency arithmetic and statistics where the trace line {"op","args","result"} returns the provenance with the number, the refusals teach the route forward, and the same inputs always yield the same bytes.

Every op answers with the trace line — one JSON object on stdout carrying the op, the args, and the result together: the provenance inseparable from the number.

One file here is written by a human: [HUMAN.md](HUMAN.md) — the collaborator's note, and the only human-written file in the repository. Everything else is machine-composed through the governed route: the seats' work, the records at `.plans/`, the engine — the verbatim port of hikari's canonical home.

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

The envelope is the framework's shape; the `line` member's value is the engine's own stdout bytes, verbatim — the provenance inseparable at every surface.

## The facts

- **Zero runtime dependencies** — `dependencies = []`: pure stdlib by law. The MCP surface rides the optional `[mcp]` extra; the core never imports it.
- **Python >= 3.11** — the supported matrix: 3.11, 3.12, 3.13, 3.14.
- **MIT licensed** — see [LICENSE](LICENSE).
- **The version** — no `--version` flag ships; the version lives in the package metadata (`pip show kepric-calculate`) and the module attribute `kepric_calculate.__version__`.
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
| `binom-test` | the exact binomial tail p of k in n at p (one or two sided) |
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
