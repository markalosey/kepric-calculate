# THE GOOGLE GENESIS ASSESSMENT — THE THREEPART PATTERN'S APPLICATION (document three)

<!-- The collaborator's hand, 2026-11-29. RECORDED VERBATIM — the claim source's own bytes. -->

## 1. Evaluation of the Concept ("The Three-Part Refusal")

The essay argues that errors at machine/agent seams should be structured as repair instructions (Expected, Found, Next-action) rather than passive verdicts, normalized at a single total execution boundary (Success | Refusal | Error).

### Where the Concept Succeeds

• High Leverage for LLM Self-Correction: Traditional Python stack traces burn tokens on internal call frames while starving the model of valid alternatives. Giving an LLM Expected + Found + Next-action turns a dead-end exception into an immediate, actionable retry prompt without human intervention.

• Eliminating "Silent Success" Ambiguity: Refusing on empty arrays, k > n combinations, or 0^0 rather than returning 0 or 1 prevents downstream agent hallucination—a critical failure mode in automated reasoning pipelines.

• The Refusal (4xx) vs. Error (5xx) Split: Separating caller mistakes (retryable after repair) from internal system crashes (escalate to operator) directly addresses agent retry loops ("thrashing").

### Conceptual Weaknesses & Blind Spots

• Prompt-Injection Amplification Risk: The article mandates that found must be "specific and verbatim. The actual received value, quoted or repr'd." In an agentic system processing untrusted external data, echoing raw, unsanitized input strings verbatim inside Found creates a direct reflection vector for indirect prompt injection inside the error channel.

• Token Bloat vs. Machine Readability: While shorter than a stack trace, rendering verbose English prose sentences ("division by zero is mathematically impossible; no number is the quotient of n / 0") on every tool error still wastes tokens compared to compact structured JSON errors ({"code": "ZERO_DIVISOR", "expected": "b != 0", "fix": ...}), especially when stderr has to be parsed back into structured fields by downstream middleware.

• Reinventing Functional Error Handling: As the author acknowledges, the pattern is essentially Rust's Result<T, E> / Elm's compiler diagnostics applied to Python CLI/MCP seams—valuable as a disciplined convention, though not fundamentally novel.

## 2. Theory vs. Reality: How kepric-calculate Implements It

In his LinkedIn comment, Losey notes: "I only have one codebase where every part of this is in place... There is some evolutionary version of it in my codebases going back a year."

Auditing calculate.py, catalog.py, and serve.py proves kepric-calculate is indeed an earlier evolutionary version—it captures the spirit of the pattern but violates at least six core rules defined in the essay:

| Essay Principle | Rule in Article | Reality in kepric-calculate |
|---|---|---|
| 1. Refusal vs. Error Split | Distinguish Outcome.REFUSAL (caller fixable) from Outcome.ERROR (system crash). | Violated. calculate.py collapses everything into REFUSED + exit 1. Even internal RecursionError or unexpected OverflowError is labeled REFUSED with hardcoded advice to "use log-factorial/log-combination"—even if the user called power or sum. |
| 2. "Nothing Raises Past the Guard" | "The boundary converts once — catch, normalize, record, return... No double handling." | Violated. Passing a >4,300-digit integer triggers _refuse() inside _parse_number(), returns None, and triggers a second _refuse() in _require_operands()—emitting two REFUSED blocks on stderr. |
| 3. "Render, Never Re-Author" | One structured Refusal dataclass rendered into console, logs, docs, and wire from one source. | Violated. There is no Refusal dataclass or Refused exception in calculate.py. Every function hand-writes raw string literals to sys.stderr.write(...)—meaning prose is manually re-authored dozens of times across calculate.py, catalog.py, and serve.py. |
| 4. "Single Source of Truth for Docs" | Docstrings ("Refuses when:") render directly into tool help and runtime validation so docs cannot drift. | Violated. Docstrings are static prose; catalog.py scrapes argparse help= strings and joins them with a manually maintained _USAGE_GUIDANCE dictionary. |
| 5. "Be Honest at the Exit" | Every failure must carry the REFUSED shape. | Partially Violated. Missing flags or unknown subcommands exit with code 2 and print raw argparse usage text (usage: calculate.py ...), bypassing the three-part refusal shape entirely. |
| 6. "Wire / API Parity" | Wire errors render cleanly from the same structured object without corruption. | Compromised. serve.py passes raw stderr_text into ouncemcp.InvalidInput, which (as noted in serve.py's own U3 DATUM comment) silently redacts URLs and file paths—mutating the verbatim Found field. |

## Bottom-Line Assessment

• The Concept: 8.5 / 10. Standardizing agent tool boundaries around Expected / Found / Next-action with a strict Refusal vs. Error split is a practical, high-ROI pattern for building reliable LLM tools—provided you sanitize Found against prompt injection.

• The Implementation (kepric-calculate): 6 / 10. It successfully delivers the user-facing benefit (clear, self-correcting error messages for LLMs on most common inputs), but under the hood it relies on hand-written stderr string formatting, double-fires refusals on certain edge cases, and conflates internal engine faults with caller mistakes.
