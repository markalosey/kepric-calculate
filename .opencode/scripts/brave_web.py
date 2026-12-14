#!/usr/bin/env python3
"""brave_web.py — THE FAMILY'S WEB ENGINE (build/engine; the design:
design/synthesis; the checkpoint ruled 2026-12-10): search + extract +
context + lookup — the Brave plane's instrument.

THE CLASS THIS ENGINE CURES: the Tavily loss left the seats without the
external-information channel (search, extraction, documentation lookup),
and the Brave plane — the collaborator's added key — had no instrument.
This engine is that instrument: four subcommands over three API surfaces
(Brave web/search, Brave llm/context, Context7), the markdown-string
serve the consumers' idiom.

THE OPS (the brief §1's grammar; every op's body rides its slice):
  search   Brave web/search GET (the X-Subscription-Token header; the
           block model served as markdown sections; the collapse case
           byte-familiar to the current form).
  extract  the engine's DIRECT fetch of a JSON array of URLs — per-URL
           20s, HTML stripped to text — never llm_context.
  context  Brave llm/context GET (the NEW op; the plan option the
           battery's first fire answers).
  lookup   Context7 re-homed, the contract untouched — the conditional
           resolve step, then the doc fetch.

Purpose: the Brave plane's web engine — the external-information
channel's instrument; the generated wrapper invokes this script's
subcommands with --flag=value argv (the plain-engine form).

Refuses when: the wire is the engine's lane, and every failure is a
ThreePart refusal (expected / found / next-action) on stderr at exit 1 —
never an auto-retry, never a silent fallback, never a bare "Error:"
string, never a traceback. The typed API codes (SUBSCRIPTION_TOKEN_INVALID,
RATE_LIMITED, QUOTA_LIMITED, OPTION_NOT_IN_PLAN, CREDIT_EXHAUSTED) map to
named refusals carrying the API's detail VERBATIM in Found; the unmapped
family rides the generic carrier; the network family names the endpoint
and the timeout; an absent BRAVE_API_KEY (search + context) or
CONTEXT7_API_KEY (lookup) refuses naming the key; a bound or enum
violation refuses naming the legal set; the argparse parser's own usage
errors refuse doctrine-shaped (the never-a-bare-usage form).

Re-run: the same invocation, the same wire request — the engine is
stateless (no store, no session, no cache); the served envelope discloses
safesearch, goggles, and the goggle-mutation flags honestly.

Touches: the wire (this engine's lane IS the wire — never the
zero-network claim), stdout (the markdown serve), stderr (the refusals).
No local files, no store, no manifest.

Provenance: the engine brief synthesize/engine-brief (togo, 2026-12-10);
the banked shapes adopted from path_info.py (the refusal carrier and the
doctrine parser — the CF-3 internal-engine construction precedent); the
family's markdown-serve idiom from web.ts (the handwritten wrapper this
engine succeeds); the FIXED FOUR's engine-law return forms.

Construction: STDLIB ONLY — urllib.request + urllib.parse, gzip, json,
html.parser, argparse, os, sys. Exit codes: 0 every serve (the markdown
envelope on stdout), 1 EVERY refusal (the ThreePart on stderr, the
parser's usage errors included). The engine NEVER prints a refusal on
stdout, NEVER serves data on stderr.

Usage:
    uv run python scripts/brave_web.py <subcommand> [--flag=value ...]

Exit codes: 0 = the op served (markdown on stdout); 1 = a named refusal
(ThreePart on stderr); 2 is never used — the parser's usage errors refuse
at exit 1 (the doctrine form).
"""

from __future__ import annotations

import argparse
import gzip
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from html.parser import HTMLParser
from typing import Any, ClassVar, NoReturn


class TextStripParser(HTMLParser):
    """The extract lane's HTML-to-text stripper: script/style bodies dropped,
    text nodes joined, whitespace normalized.

    Purpose: the one text-extraction surface the direct fetch rides — HTML in,
    normalized text out.
    Refuses when: never — the parser serves what the page carries.
    Re-run: the same bytes, the same text.
    Touches: the in-memory text accumulator alone.
    Provenance: the brief §1.2 (the strip contract, stdlib html.parser).
    """

    _SKIP: ClassVar[set[str]] = {"script", "style"}

    def __init__(self) -> None:
        super().__init__()
        self._chunks: list[str] = []
        self._skipping = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag in self._SKIP:
            self._skipping += 1

    def handle_endtag(self, tag: str) -> None:
        if tag in self._SKIP and self._skipping:
            self._skipping -= 1

    def handle_data(self, data: str) -> None:
        if not self._skipping:
            self._chunks.append(data)

    def text(self) -> str:
        return " ".join(" ".join(self._chunks).split())


def _extract_url(url: str) -> tuple[bool, str]:
    """One URL's direct fetch — the extract lane's per-URL step: success
    (True, the text), failure (False, the reason); the batch continues.

    Purpose: the fetch-and-strip for one URL (scheme gate, 20s timeout,
    gzip decode, HTML strip, text/json serve, the content-type refusal).
    Refuses when: never a raise — the per-URL failures ride the served
    envelope's sections (the batch contract).
    Re-run: the same URL, the same fetch.
    Touches: the wire (the direct fetch).
    Provenance: the brief §1.2 (the per-URL contract, web.ts:152-171's shape).
    """
    if not url.startswith(("http://", "https://")):
        return False, "a non-http/https scheme"
    request = urllib.request.Request(
        url,
        headers={
            "Accept": "text/html, application/xhtml+xml, text/plain, application/json, */*",
            "Accept-Encoding": "gzip",
            "User-Agent": "kepric-web-engine/1.0",
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=EXTRACT_PER_URL_TIMEOUT_SECONDS) as response:
            content_type = response.headers.get("Content-Type", "")
            body = _decode_body(response.read())
    except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError, OSError) as exc:
        return False, f"{type(exc).__name__}: {exc}"
    main_type = content_type.split(";")[0].strip().lower()
    if main_type in ("text/html", "application/xhtml+xml"):
        parser = TextStripParser()
        try:
            parser.feed(body.decode("utf-8", errors="replace"))
            parser.close()
        except Exception as exc:  # the strip never crashes the batch
            return False, f"strip failure: {type(exc).__name__}: {exc}"
        return True, parser.text()
    if main_type.startswith("text/") or main_type == "application/json":
        return True, body.decode("utf-8", errors="replace")
    return False, f"unsupported content type: {main_type}"


# --- The constants table (the brief §1.0d — disclosed, never hidden) ---

# The Brave plane's endpoints (the captures' bytes, W:9 / L:9).
BRAVE_API_BASE = "https://api.search.brave.com/res/v1"
WEB_SEARCH_URL = f"{BRAVE_API_BASE}/web/search"
LLM_CONTEXT_URL = f"{BRAVE_API_BASE}/llm/context"

# The lookup lane's Context7 endpoints (web.ts:217/:236, the contract
# untouched).
CONTEXT7_LIBS_SEARCH_URL = "https://context7.com/api/v2/libs/search"
CONTEXT7_DOCS_CONTEXT_URL = "https://context7.com/api/v2/context"

# The extract fetch-cost bound (the design's ruling — disclosed in the
# refusal, never silent truncation).
EXTRACT_MAX_URLS = 10

# The goggles bound (the API's own, W:34 / L:34).
GOGGLES_MAX = 3

# The timeouts (the current lane's TIMEOUTS precedent, web.ts:7-12;
# extract's per-URL 20s the design's ruling).
SEARCH_TIMEOUT_SECONDS = 30.0
CONTEXT_TIMEOUT_SECONDS = 30.0
EXTRACT_PER_URL_TIMEOUT_SECONDS = 20.0
LOOKUP_TIMEOUT_SECONDS = 30.0

# The request header set (the captures' samples, W:139-141 / L:140-142).
BRAVE_ACCEPT = "application/json"
BRAVE_ACCEPT_ENCODING = "gzip"

# The typed-error next-actions (the brief §2's refusal contract, each
# mapped; the API's detail rides Found verbatim).
_TYPED_ERROR_REFUSALS: dict[str, tuple[str, str]] = {
    "SUBSCRIPTION_TOKEN_INVALID": (
        "a valid Brave subscription token at BRAVE_API_KEY",
        "check the key's value at the API dashboard",
    ),
    "RATE_LIMITED": (
        "the request rate within the plan's window",
        "wait for the plan's rate window and retry — the engine never auto-retries",
    ),
    "QUOTA_LIMITED": (
        "the request quota within the plan's limit",
        "the plan's quota is exhausted — the pricing page names the tiers "
        "(the family's plan facts: open data, design §7.2)",
    ),
    "OPTION_NOT_IN_PLAN": (
        "the key's plan to carry the option this op requires (web for search; llm_context for context)",
        "compare plans at https://api-dashboard.search.brave.com/documentation/pricing — whether THIS key's "
        "plan carries llm_context is the carried open datum: the battery's first context fire answers",
    ),
    "CREDIT_EXHAUSTED": (
        "credit remaining on the subscription",
        "top up the subscription's credit at the dashboard",
    ),
}


class ThreePartRefusalError(Exception):
    """The error doctrine's carrier (path_info.py's precedent shape):
    expected / found / next-action — the refusal is data, never a bare
    error dump.

    Purpose: carry the three parts of every refusal this engine names.
    Refuses when: never — the carrier never refuses; it is raised.
    Re-run: n/a — the exception, not an op.
    Touches: nothing (the exception object alone).
    Provenance: path_info.py:98-111 (the banked form, the brief §1.0a).
    """

    def __init__(self, expected: str, found: str, next_action: str) -> None:
        self.expected = expected
        self.found = found
        self.next_action = next_action
        super().__init__(f"REFUSED — Expected: {expected} Found: {found} Next-action: {next_action}")


def refuse(expected: str, found: str, next_action: str) -> NoReturn:
    """Raise the doctrine-shaped refusal (main prints it, exit 1).

    Purpose: the one refusal verb — every named refusal in the engine rides
    this helper.
    Refuses when: never on its own — it IS the refusal (it raises).
    Re-run: n/a — the raise, not an op.
    Touches: nothing (the raise alone).
    Provenance: path_info.py:109-111 (the banked form, the brief §1.0a).
    """
    raise ThreePartRefusalError(expected, found, next_action)


class BraveWebArgumentParser(argparse.ArgumentParser):
    """The error doctrine applied to the CLI parser's own usage errors: an
    unknown op, a missing required argument, or a contradictory flag pair
    is a REFUSAL carrying expected / found / next-action — never a bare
    usage dump on an undocumented exit code. The next-action IS the usage
    line: it names the legal ops and flags, every one of which exists on
    this surface.

    Purpose: the never-a-bare-usage parser (the frozen argparse spine's
    own class).
    Refuses when: any argparse usage error — an unknown subcommand, a
    missing required flag, an unknown flag — refuses doctrine-shaped.
    Re-run: the same argv, the same refusal bytes.
    Touches: stderr (via main's catch), exit 1.
    Provenance: path_info.py:114-128 (the banked form, the brief §1.0b).
    """

    def error(self, message: str) -> NoReturn:
        usage = " ".join(self.format_usage().split())
        refuse(
            "a well-formed command: a known op (search | extract | context | lookup), each with its required arguments",
            f"{message} (legal form: {usage})",
            f"re-run with the legal form — {usage}",
        )


def _require_brave_key() -> str:
    """The absent-key gate for the Brave ops (search + context).

    Purpose: refuse honestly when BRAVE_API_KEY is absent — the key is the
    Brave plane's only credential (the X-Subscription-Token).
    Refuses when: BRAVE_API_KEY is absent from the environment.
    Re-run: set the key and the same invocation proceeds.
    Touches: the environment (read-only), never the wire (the gate fires
    before any fetch).
    Provenance: the brief §2 (the absent-key refusal, verbatim).
    """
    key = os.environ.get("BRAVE_API_KEY")
    if not key:
        refuse(
            "BRAVE_API_KEY set in the environment (the .env contract — the collaborator's added key, "
            "the founding input)",
            "the variable absent from the environment",
            "add BRAVE_API_KEY to the tree's .env (or export it) and retry — the key is the Brave plane's "
            "only credential (the X-Subscription-Token)",
        )
    return key


def _decode_body(raw: bytes) -> bytes:
    """Decode a response body: gzip when the payload carries the magic, the
    raw bytes otherwise.

    Purpose: the gzip handling both captures' samples pin (Accept-Encoding:
    gzip sent on every Brave call).
    Refuses when: never on shape — a corrupt gzip raises into the caller's
    network-error family.
    Re-run: deterministic — the same bytes, the same decode.
    Touches: the in-memory body alone.
    Provenance: the brief §1.0a/§1.2 (the gzip decode, W:139-142 / L:140-142).
    """
    if raw[:2] == b"\x1f\x8b":
        return gzip.decompress(raw)
    return raw


def _http_get_json(url: str, headers: dict[str, str], timeout: float, endpoint_label: str) -> Any:
    """The request helper: the urllib GET, the gzip decode, the five
    typed-code error mappings (the API's detail in Found), the unmapped
    family's generic carrier, the network-error family.

    Purpose: the one fetch lane every Brave/Context7 GET rides — JSON in,
    parsed JSON out, every failure a ThreePart refusal.
    Refuses when: the HTTP error envelope carries a typed code (the five
    mapped ones each named, detail verbatim) or any unmapped status; a
    URLError / timeout / non-JSON body refuses naming the endpoint and
    the timeout constant. NO auto-retries, NO silent fallbacks.
    Re-run: the same request, the same refusal or the same serve.
    Touches: the wire (the fetch), stdout never (a refusal raises).
    Provenance: the brief §2 (the refusal contract, R4 whole).
    """
    request = urllib.request.Request(url, headers=headers, method="GET")
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            body = _decode_body(response.read())
    except urllib.error.HTTPError as exc:
        try:
            envelope = json.loads(_decode_body(exc.read()))
            code = str(envelope.get("error", {}).get("code", ""))
            detail = str(envelope.get("error", {}).get("detail", exc.reason))
        except (ValueError, OSError):
            code = ""
            detail = str(exc.reason)
        if code in _TYPED_ERROR_REFUSALS:
            expected, next_action = _TYPED_ERROR_REFUSALS[code]
            refuse(expected, f"{code} — {detail}", next_action)
        refuse(
            "a fetch that succeeds within the endpoint's contract",
            f"{code or exc.code} — {detail}",
            f"the endpoint's error family — read the detail and the API dashboard "
            f"(endpoint {endpoint_label}); the engine never auto-retries",
        )
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        refuse(
            f"a reachable endpoint at {endpoint_label} within the {timeout}s timeout",
            f"the fetch failed — {type(exc).__name__}: {exc}",
            f"check the network/endpoint and re-run — the engine never auto-retries "
            f"(endpoint {endpoint_label}, timeout {timeout}s)",
        )
    try:
        return json.loads(body)
    except ValueError as exc:
        refuse(
            f"a JSON body from {endpoint_label}",
            f"the body is not JSON — {type(exc).__name__}: {exc}",
            f"check the endpoint's content contract and re-run (endpoint {endpoint_label})",
        )


def brave_get_json(url: str, params: dict[str, Any], timeout: float, endpoint_label: str) -> Any:
    """The Brave GET: the query-string encode + the request header set +
    the request helper.

    Purpose: the one Brave fetch lane (search + context both ride it).
    Refuses when: BRAVE_API_KEY absent (the gate); every refusal the
    request helper names (the typed codes, the network family).
    Re-run: the same request, the same refusal or the same serve.
    Touches: the wire, the environment (the key, read-only).
    Provenance: the brief §1.1/§1.3 + §2 (the header set W:139-141 / L:140-142).
    """
    key = _require_brave_key()
    url_with_params = f"{url}?{urllib.parse.urlencode(params, doseq=True)}"
    headers = {
        "Accept": BRAVE_ACCEPT,
        "Accept-Encoding": BRAVE_ACCEPT_ENCODING,
        "X-Subscription-Token": key,
    }
    return _http_get_json(url_with_params, headers, timeout, endpoint_label)


# The multi-block render's fallback order (mixed.main absent; the brief §1.1).
_SEARCH_BLOCK_ORDER = ("web", "news", "videos", "discussions", "faq", "infobox", "locations")


def _validate_query(raw: str | None) -> str:
    """The shared query bound (search + context): required, 1-600 characters,
    at most 75 words (W:22 / L:22).

    Purpose: the one query gate both Brave ops ride — the bound refused
    doctrine-shaped, never delegated to the API.
    Refuses when: the query is absent or empty, longer than 600 characters,
    or more than 75 words.
    Re-run: the same value, the same verdict.
    Touches: nothing (the validation alone).
    Provenance: the brief §1.1/§1.3 (q's bound, W:22 / L:22).
    """
    if raw is None or not raw.strip():
        refuse(
            "a query (1-600 characters, at most 75 words)",
            "the query absent or empty",
            "pass --query=<the query> (1-600 characters, at most 75 words)",
        )
    if len(raw) > 600:
        refuse(
            "a query of at most 600 characters",
            f"{len(raw)} characters",
            "shorten the query to 600 characters or fewer",
        )
    if len(raw.split()) > 75:
        refuse(
            "a query of at most 75 words",
            f"{len(raw.split())} words",
            "shorten the query to 75 words or fewer",
        )
    return raw


def _validate_goggles(raw: str | None) -> list[str]:
    """The goggles gate (search + context): URL-hosted only — a single
    goggle URL or a JSON array of up to 3; no default ever.

    Purpose: the re-ranking surface's one validator — the neutral index
    the default posture, the inline form refused naming the deferral.
    Refuses when: an unparseable array; a non-string element; an inline
    goggle definition (the grammar uncaptured); more than 3 URLs.
    Re-run: the same value, the same verdict.
    Touches: nothing (the validation alone).
    Provenance: the brief §3 (W:35 / L:34; the bound GOGGLES_MAX).
    """
    if raw is None or not raw.strip():
        return []
    stripped = raw.strip()
    if stripped.startswith("["):
        try:
            parsed = json.loads(stripped)
        except ValueError:
            refuse(
                "a goggle URL (http/https), or a JSON array of up to 3",
                f"an unparseable JSON array — {stripped[:80]}",
                "pass a JSON array of goggle URLs (http/https), at most 3",
            )
        if not isinstance(parsed, list) or not all(isinstance(item, str) for item in parsed):
            refuse(
                "a JSON array of goggle URL strings",
                f"a non-array or a non-string element — {stripped[:80]}",
                "pass a JSON array of goggle URLs (http/https), at most 3",
            )
        urls = list(parsed)
    else:
        urls = [stripped]
    if len(urls) > GOGGLES_MAX:
        refuse(
            f"at most {GOGGLES_MAX} goggle URLs (the API's own bound)",
            f"{len(urls)} goggle URLs",
            "pass at most 3 goggle URLs",
        )
    for url in urls:
        if not (url.startswith("http://") or url.startswith("https://")):
            refuse(
                "a goggle URL (http/https), or a JSON array of up to 3",
                "an inline goggle definition — the definition grammar is uncaptured "
                "(open data, design §7.1); the URL-hosted form is the captured contract",
                "host the goggle and pass its URL, or wait for the goggles-documentation capture",
            )
    return urls


def _render_result_rows(results: list[Any], collapsed: bool) -> list[str]:
    """The result-row renderer (search's two forms): the under-block
    #### N. form, and the collapse case's ### N. form byte-familiar to
    the current instrument.

    Purpose: the one row form both render paths ride — the field extractors
    shared (title/name/question heads; description/long_desc/answer quotes).
    Refuses when: never — the rendering serves what the response carries.
    Re-run: the same rows, the same lines.
    Touches: nothing (the composition alone).
    Provenance: the brief §1.1 (W:58-98 + web.ts:113-118's collapse).
    """
    lines: list[str] = []
    for index, row in enumerate(results, start=1):
        if not isinstance(row, dict):
            continue
        head = row.get("title") or row.get("name") or row.get("question") or "(untitled)"
        marker = "###" if collapsed else "####"
        lines.append(f"{marker} {index}. {head}")
        if row.get("url"):
            lines.append(f"URL: {row['url']}")
        description = row.get("description") or row.get("long_desc") or row.get("answer")
        if description:
            lines.append(f"> {description}")
        age = row.get("age") or row.get("page_age")
        if age:
            lines.append(f"Age: {age}")
        schema_names: list[str] = []
        for schema in row.get("schemas") or []:
            if isinstance(schema, dict):
                kind = schema.get("@type") or schema.get("type")
                if kind:
                    schema_names.append(str(kind))
        if schema_names:
            lines.append(f"> schema: {', '.join(schema_names)}")
        lines.append("")
    return lines


def op_search(args: argparse.Namespace) -> None:
    """search — Brave web/search GET: the block model served as markdown
    sections, the collapse case byte-familiar to the current form.

    Purpose: the web-search op (the external-information channel's front
    door).
    Refuses when: query absent/ill-bound (1-600 chars + <=75 words);
    count outside 1-20; offset outside 0-9; result_filter outside the
    vertical enum; safesearch outside off|moderate|strict; freshness
    outside the age enum; the goggles surface's refusals; the absent key;
    the typed codes; the network family. (The body lands at slice 2.)
    Re-run: the same flags, the same wire request.
    Touches: the wire, stdout (the markdown serve), stderr (refusals).
    Provenance: the brief §1.1 (search's whole contract).
    """
    query = _validate_query(args.query)
    params: dict[str, Any] = {"q": query, "text_decorations": "false"}
    if args.count is not None:
        if not args.count.isdigit() or not 1 <= int(args.count) <= 20:
            refuse(
                "count within 1-20 (the API default 20 stands; count only applies to web results)",
                f"count={args.count!r}",
                "pass --count=<1-20>",
            )
        params["count"] = args.count
    if args.offset is not None:
        if not args.offset.isdigit() or not 0 <= int(args.offset) <= 9:
            refuse(
                "offset within 0-9 (at most 10 pages; pages may overlap)",
                f"offset={args.offset!r}",
                "pass --offset=<0-9>",
            )
        params["offset"] = args.offset
    if args.result_filter is not None:
        legal = {"discussions", "faq", "infobox", "news", "query", "videos", "web", "locations"}
        requested = [part.strip() for part in args.result_filter.split(",") if part.strip()]
        unknown = [part for part in requested if part not in legal]
        if unknown:
            refuse(
                "result_filter values from discussions|faq|infobox|news|query|videos|web|locations",
                f"unknown values: {', '.join(unknown)}",
                "pass --result_filter=<comma-delimited verticals> (the verticals serve inline)",
            )
        params["result_filter"] = ",".join(requested)
    if args.safesearch is not None:
        if args.safesearch not in {"off", "moderate", "strict"}:
            refuse(
                "safesearch of off | moderate | strict (the API default moderate stands)",
                f"safesearch={args.safesearch!r}",
                "pass --safesearch=<off|moderate|strict>",
            )
        params["safesearch"] = args.safesearch
    if args.freshness is not None:
        fresh = args.freshness.strip()
        looks_like_range = len(fresh) == 22 and fresh[10:12] == "to"
        if fresh not in {"pd", "pw", "pm", "py"} and not looks_like_range:
            refuse(
                "freshness of pd | pw | pm | py | YYYY-MM-DDtoYYYY-MM-DD",
                f"freshness={args.freshness!r}",
                "pass --freshness=<pd|pw|pm|py|YYYY-MM-DDtoYYYY-MM-DD>",
            )
        params["freshness"] = fresh
    goggles = _validate_goggles(args.goggles)
    if goggles:
        params["goggles"] = goggles
    data = brave_get_json(WEB_SEARCH_URL, params, SEARCH_TIMEOUT_SECONDS, "web/search")
    if not isinstance(data, dict):
        refuse(
            "the web/search block envelope (query, web, news, mixed, ...)",
            f"a {type(data).__name__} body",
            "check the endpoint's content contract and re-run (endpoint web/search)",
        )
    query_raw = data.get("query")
    q_block = query_raw if isinstance(query_raw, dict) else {}
    blocks = {
        key: value for key, value in data.items() if isinstance(value, dict) and isinstance(value.get("results"), list)
    }
    resultful = {key for key, block in blocks.items() if block.get("results")}
    if not resultful:
        print(f'No results found for: "{query}"')
        return
    lines: list[str] = [f'## Results for: "{query}"']
    if q_block.get("altered"):
        lines.append(f"> query altered to: {q_block['altered']}")
    effective_safesearch = args.safesearch if args.safesearch is not None else "moderate"
    lines.append(f"> safesearch: {effective_safesearch}")
    if goggles:
        lines.append(f"> goggles applied: {', '.join(goggles)}")
    order: list[str] = []
    mixed_raw = data.get("mixed")
    mixed = mixed_raw if isinstance(mixed_raw, dict) else {}
    for section in ("main", "top", "side"):
        for reference in mixed.get(section) or []:
            if not isinstance(reference, dict):
                continue
            block_type = reference.get("type")
            if isinstance(block_type, str) and block_type in resultful and block_type not in order:
                order.append(block_type)
    for block_type in _SEARCH_BLOCK_ORDER:
        if block_type in resultful and block_type not in order:
            order.append(block_type)
    web_results = blocks.get("web", {}).get("results") or []
    non_web = [block_type for block_type in order if block_type != "web"]
    if web_results and not non_web:
        lines.extend(_render_result_rows(web_results, collapsed=True))
    else:
        for block_type in order:
            block = blocks[block_type]
            lines.append(f"### {block_type.capitalize()}")
            if block.get("mutated_by_goggles"):
                lines.append("> mutated_by_goggles: true")
            lines.extend(_render_result_rows(block["results"], collapsed=False))
    if q_block.get("more_results_available"):
        current_offset = int(args.offset) if args.offset is not None else 0
        if current_offset < 9:
            lines.append(f"> more results available: true — pass offset={current_offset + 1} (0-9)")
    print("\n".join(lines))


def op_extract(args: argparse.Namespace) -> None:
    """extract — the engine's DIRECT fetch of a JSON array of URLs (per-URL
    20s, HTML stripped to text), never llm_context.

    Purpose: the extraction op — page content for grounding.
    Refuses when: urls is not a JSON array of URL strings; more than
    EXTRACT_MAX_URLS=10; a non-http/https scheme (per-URL failures are
    served, the batch continues). (The body lands at slice 3.)
    Re-run: the same urls, the same fetches.
    Touches: the wire (the direct fetches), stdout, stderr.
    Provenance: the brief §1.2 (extract's whole contract).
    """
    try:
        parsed = json.loads(args.urls)
    except ValueError:
        refuse(
            "a JSON array of URL strings",
            f"unparseable JSON — {args.urls[:80]}",
            "pass --urls=<a JSON array of URL strings> (at most 10)",
        )
    if not isinstance(parsed, list) or not all(isinstance(item, str) for item in parsed):
        refuse(
            "a JSON array of URL strings",
            f"a non-array or a non-string element — {args.urls[:80]}",
            "pass --urls=<a JSON array of URL strings> (at most 10)",
        )
    urls = [item.strip() for item in parsed]
    if len(urls) > EXTRACT_MAX_URLS:
        refuse(
            f"at most {EXTRACT_MAX_URLS} URLs per extract (the fetch-cost bound, disclosed)",
            f"{len(urls)} URLs",
            f"pass at most {EXTRACT_MAX_URLS} URLs per call — never silent truncation",
        )
    if not urls:
        print("No content extracted from the provided URLs.")
        return
    sections: list[str] = []
    for url in urls:
        ok, payload = _extract_url(url)
        if ok:
            sections.append(f"## Extracted: {url}")
            sections.append("")
            sections.append(payload)
            sections.append("")
            sections.append("---")
        else:
            sections.append(f"## Failed to extract: {url}")
            sections.append(f"Reason: {payload}")
            sections.append("---")
    print("\n".join(sections))


def op_context(args: argparse.Namespace) -> None:
    """context — Brave llm/context GET (the NEW op): pre-extracted web
    content for LLM grounding.

    Purpose: the grounding op — the plan option the battery's first fire
    answers.
    Refuses when: query ill-bound (1-600 chars + <=75 words); count
    outside 1-50; max_urls outside 1-50; max_tokens outside 1024-32768;
    max_tokens_per_url outside 512-8192; threshold outside
    disabled|strict|lenient|balanced; the goggles surface's refusals;
    the absent key; OPTION_NOT_IN_PLAN carried honestly; the network
    family. (The body lands at slice 4.)
    Re-run: the same flags, the same wire request.
    Touches: the wire, stdout, stderr.
    Provenance: the brief §1.3 (context's whole contract).
    """
    query = _validate_query(args.query)

    def _int_or_refuse(raw: str, flag: str, legal: str, low: int, high: int) -> int:
        try:
            value: int | None = int(raw)
        except ValueError:
            value = None
        if value is None or not low <= value <= high:
            refuse(
                f"{flag} within {legal}",
                f"the received {flag}: {raw!r}",
                f"re-run with {flag} within {legal} (the API's own bound)",
            )
        return value

    params: dict[str, Any] = {"q": query}
    if args.count is not None:
        params["count"] = str(_int_or_refuse(args.count, "count", "1-50", 1, 50))
    if args.max_urls is not None:
        params["maximum_number_of_urls"] = str(_int_or_refuse(args.max_urls, "max_urls", "1-50", 1, 50))
    if args.max_tokens is not None:
        params["maximum_number_of_tokens"] = str(
            _int_or_refuse(args.max_tokens, "max_tokens", "1024-32768", 1024, 32768)
        )
    if args.max_tokens_per_url is not None:
        params["maximum_number_of_tokens_per_url"] = str(
            _int_or_refuse(args.max_tokens_per_url, "max_tokens_per_url", "512-8192", 512, 8192)
        )
    if args.threshold is not None:
        if args.threshold not in {"disabled", "strict", "lenient", "balanced"}:
            refuse(
                "threshold of disabled | strict | lenient | balanced (the API default lenient stands)",
                f"threshold={args.threshold!r}",
                "pass --threshold=<disabled|strict|lenient|balanced>",
            )
        params["context_threshold_mode"] = args.threshold
    if args.freshness is not None:
        fresh = args.freshness.strip()
        looks_like_range = len(fresh) == 22 and fresh[10:12] == "to"
        if fresh not in {"pd", "pw", "pm", "py"} and not looks_like_range:
            refuse(
                "freshness of pd | pw | pm | py | YYYY-MM-DDtoYYYY-MM-DD",
                f"freshness={args.freshness!r}",
                "pass --freshness=<pd|pw|pm|py|YYYY-MM-DDtoYYYY-MM-DD>",
            )
        params["freshness"] = fresh
    if args.safesearch is not None:
        if args.safesearch not in {"off", "moderate", "strict"}:
            refuse(
                "safesearch of off | moderate | strict (unset applies no filtering except local recall)",
                f"safesearch={args.safesearch!r}",
                "pass --safesearch=<off|moderate|strict>",
            )
        params["safesearch"] = args.safesearch
    goggles = _validate_goggles(args.goggles)
    if goggles:
        params["goggles"] = goggles
    data = brave_get_json(LLM_CONTEXT_URL, params, CONTEXT_TIMEOUT_SECONDS, "llm/context")
    if not isinstance(data, dict):
        refuse(
            "the llm/context envelope (grounding, sources)",
            f"a {type(data).__name__} body",
            "check the endpoint's content contract and re-run (endpoint llm/context)",
        )
    grounding_raw = data.get("grounding")
    grounding = grounding_raw if isinstance(grounding_raw, dict) else {}
    generic_raw = grounding.get("generic")
    generic = generic_raw if isinstance(generic_raw, list) else []
    poi_raw = grounding.get("poi")
    poi = poi_raw if isinstance(poi_raw, dict) else None
    map_raw = grounding.get("map")
    map_items = map_raw if isinstance(map_raw, list) else []
    if not generic and poi is None and not map_items:
        print(f"No context found for: {query}.")
        return
    lines: list[str] = [f"## Context for: {query}"]
    if goggles:
        lines.append(f"> goggles applied: {', '.join(goggles)}")
    for item in generic:
        if not isinstance(item, dict):
            continue
        lines.append(f"### {item.get('title') or '(untitled)'}")
        if item.get("url"):
            lines.append(f"URL: {item['url']}")
        for snippet in item.get("snippets") or []:
            lines.append(f"> {snippet}")
        lines.append("")
    if poi is not None:
        lines.append(f"## Point of interest: {poi.get('name') or '(unnamed)'}")
        if poi.get("url"):
            lines.append(f"URL: {poi['url']}")
        for snippet in poi.get("snippets") or []:
            lines.append(f"> {snippet}")
        lines.append("")
    if map_items:
        lines.append("## Places")
        for item in map_items:
            if not isinstance(item, dict):
                continue
            lines.append(f"### {item.get('title') or item.get('name') or '(untitled)'}")
            if item.get("url"):
                lines.append(f"URL: {item['url']}")
            for snippet in item.get("snippets") or []:
                lines.append(f"> {snippet}")
        lines.append("")
    print("\n".join(lines))


def op_lookup(args: argparse.Namespace) -> None:
    """lookup — Context7 re-homed, the contract untouched: the conditional
    resolve step, then the doc fetch.

    Purpose: the documentation-first surface — for a library API question,
    the docs before the source.
    Refuses when: CONTEXT7_API_KEY absent; the library unresolvable (the
    resolve search returns zero results); the network family at both
    fetches. The empty case is SERVED (exit 0), never refused. (The body
    lands at slice 5.)
    Re-run: the same library_id + query, the same lane.
    Touches: the wire (both Context7 fetches), stdout, stderr.
    Provenance: the brief §1.4 (lookup's whole contract, web.ts:203-267).
    """
    key = os.environ.get("CONTEXT7_API_KEY")
    if not key:
        refuse(
            "CONTEXT7_API_KEY set in the environment (the lookup lane's own credential)",
            "the variable absent from the environment",
            "add CONTEXT7_API_KEY to the tree's .env (or export it) and retry",
        )
    query = args.query
    library_id = args.library_id
    headers = {"X-Context7-Api-Key": key, "Accept": "application/json", "Accept-Encoding": "gzip"}
    if library_id.startswith("/"):
        resolved_id = library_id
    else:
        resolve_params = {"libraryName": library_id, "query": query}
        resolve_url = f"{CONTEXT7_LIBS_SEARCH_URL}?{urllib.parse.urlencode(resolve_params)}"
        results = _http_get_json(resolve_url, headers, LOOKUP_TIMEOUT_SECONDS, "Context7 libs/search")
        rows_raw = results.get("results") if isinstance(results, dict) else None
        rows = rows_raw if isinstance(rows_raw, list) else []
        if not rows:
            refuse(
                "a resolvable Context7 library at library_id",
                f'Library not found: "{library_id}" — the resolve search returned zero results',
                "try a different name — a Context7-compatible id, e.g. /vercel/next.js, skips the resolve step",
            )
        first_raw = rows[0]
        first = first_raw if isinstance(first_raw, dict) else {}
        resolved_id = str(first.get("id") or "")
        if not resolved_id:
            refuse(
                "a resolvable Context7 library at library_id",
                f'the resolve search returned a row without an id for "{library_id}"',
                "try a different name — a Context7-compatible id, e.g. /vercel/next.js, skips the resolve step",
            )
    doc_params = {"libraryId": resolved_id, "query": query}
    doc_url = f"{CONTEXT7_DOCS_CONTEXT_URL}?{urllib.parse.urlencode(doc_params)}"
    doc_request = urllib.request.Request(doc_url, headers=headers)
    try:
        with urllib.request.urlopen(doc_request, timeout=LOOKUP_TIMEOUT_SECONDS) as response:
            content_type = response.headers.get("Content-Type", "")
            body = _decode_body(response.read())
    except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError, OSError) as exc:
        refuse(
            f"a reachable endpoint at Context7 docs/context within the {LOOKUP_TIMEOUT_SECONDS}s timeout",
            f"the fetch failed — {type(exc).__name__}: {exc}",
            "check the network/endpoint and re-run — never auto-retries (endpoint Context7 docs/context)",
        )
    main_type = content_type.split(";")[0].strip().lower()
    content = ""
    if main_type == "application/json":
        try:
            parsed = json.loads(body)
        except ValueError as exc:
            refuse(
                "a JSON body from Context7 docs/context",
                f"the body is not JSON — {type(exc).__name__}: {exc}",
                "check the endpoint's content contract and re-run (endpoint Context7 docs/context)",
            )
        if isinstance(parsed, dict):
            content = str(parsed.get("content") or parsed.get("context") or "")
    else:
        content = body.decode("utf-8", errors="replace")
    if not content.strip():
        print(f'No documentation found for query: "{query}" in library {resolved_id}.')
        return
    print(f"## Documentation: {resolved_id}")
    print()
    print(f'### Query: "{query}"')
    print()
    print(content)


def _add_flag(parser: argparse.ArgumentParser, *names: str, required: bool = False, help_: str) -> None:
    """Add one string flag (the wrapper's --{name}={value} form arrives as
    one token; argparse serves strings, the handlers validate).

    Purpose: the spine's one flag-adder — every flag a string, the legal
    set named in the help text (the refusal-as-discovery idiom).
    Refuses when: never — the parser's own errors ride the doctrine
    parser.
    Re-run: deterministic — the same spine every run.
    Touches: the parser object alone.
    Provenance: the brief §1.0e (the frozen flag list, the validation law).
    """
    parser.add_argument(*names, required=required, help=help_)


def build_parser() -> argparse.ArgumentParser:
    """The frozen 13-flag argparse spine + the four subcommand parsers
    (the manifest's param names EXACTLY — the flag names match, the
    wrapper composes --{name}={value}).

    Purpose: the CLI surface — the four ops, each flag's legal set named
    in its help.
    Refuses when: any usage error rides the doctrine parser (the
    never-a-bare-usage form).
    Re-run: deterministic — the same spine every run.
    Touches: the parser object alone.
    Provenance: the brief §1.0e (the frozen flag list, verified against
    manifest.yaml's param names at the brief's seat).
    """
    parser = BraveWebArgumentParser(
        prog="brave_web",
        description=(
            "brave_web — the family's web engine (build/engine): search + extract + "
            "context + lookup — the Brave plane's instrument. research is DEAD (the "
            "current web row's fourth op dies with the handwritten wrapper; the Brave "
            "plane carries no research op); lookup is PRESERVED (Context7 re-homed, "
            "the contract untouched). One markdown string per serve (exit 0, stdout); "
            "every refusal the ThreePart doctrine block (exit 1, stderr)."
        ),
    )
    ops = parser.add_subparsers(dest="subcommand", required=True, parser_class=BraveWebArgumentParser)

    p = ops.add_parser("search", help="Brave web/search GET — the block model served as markdown sections")
    _add_flag(
        p,
        "--query",
        required=True,
        help_="the search query (REQUIRED; 1-600 chars and at most 75 words)",
    )
    _add_flag(p, "--count", help_="the number of web results returned (1-20; the API default 20 stands)")
    _add_flag(p, "--offset", help_="the zero-based count-sized page index (0-9; pages may overlap)")
    _add_flag(
        p,
        "--result-filter",
        "--result_filter",
        help_="comma-delimited result types: discussions|faq|infobox|news|query|videos|web|locations",
    )
    _add_flag(p, "--safesearch", help_="off | moderate | strict (the API default moderate stands)")
    _add_flag(
        p,
        "--freshness",
        help_="pd | pw | pm | py | YYYY-MM-DDtoYYYY-MM-DD (the page-age filter)",
    )
    _add_flag(
        p,
        "--goggles",
        help_="a goggle URL (http/https), or a JSON array of up to 3 goggle URLs — never inline definitions",
    )
    p.set_defaults(func=op_search)

    p = ops.add_parser("extract", help="the engine's direct fetch — a JSON array of URLs, HTML stripped to text")
    _add_flag(
        p,
        "--urls",
        required=True,
        help_="a JSON array of URL strings (at most 10; never a bare URL)",
    )
    p.set_defaults(func=op_extract)

    p = ops.add_parser("context", help="Brave llm/context GET — pre-extracted web content for LLM grounding")
    _add_flag(
        p,
        "--query",
        required=True,
        help_="the context query (REQUIRED; 1-600 chars and at most 75 words)",
    )
    _add_flag(
        p,
        "--count",
        help_="the results-considered bound (1-50; the API default 20 stands)",
    )
    _add_flag(
        p,
        "--max-urls",
        "--max_urls",
        help_="the maximum number of different URLs (1-50; the API default 20 stands)",
    )
    _add_flag(
        p,
        "--max-tokens",
        "--max_tokens",
        help_="the approximate token budget (1024-32768; the API default 8192 stands)",
    )
    _add_flag(
        p,
        "--max-tokens-per-url",
        "--max_tokens_per_url",
        help_="the per-URL token cap (512-8192; the API default 4096 stands)",
    )
    _add_flag(
        p,
        "--threshold",
        help_="the relevance-threshold mode: disabled | strict | lenient | balanced (the API default lenient)",
    )
    _add_flag(
        p,
        "--freshness",
        help_="pd | pw | pm | py | YYYY-MM-DDtoYYYY-MM-DD (the page-age filter)",
    )
    _add_flag(
        p,
        "--safesearch",
        help_="off | moderate | strict (unset applies NO filtering except local recall, which stays strict)",
    )
    _add_flag(
        p,
        "--goggles",
        help_="a goggle URL (http/https), or a JSON array of up to 3 goggle URLs — never inline definitions",
    )
    p.set_defaults(func=op_context)

    p = ops.add_parser("lookup", help="Context7 documentation lookup — the contract untouched, re-homed")
    _add_flag(
        p,
        "--library-id",
        "--library_id",
        required=True,
        help_="the Context7 library id or name (e.g. /vercel/next.js — a leading / skips the resolve step)",
    )
    _add_flag(
        p,
        "--query",
        required=True,
        help_="the documentation query (REQUIRED)",
    )
    p.set_defaults(func=op_lookup)

    return parser


def main(argv: list[str] | None = None) -> int:
    """The dispatch: parse, route to the four handlers, catch every
    ThreePart refusal (exit 1, stderr — stdout stays byte-empty).

    Purpose: the CLI's entry — the one place the exit-code law is enforced.
    Refuses when: never on its own — the refusals ride up from the parser
    and the handlers.
    Re-run: deterministic dispatch — the same argv, the same handler.
    Touches: stdout (the handler's serve), stderr (the refusals).
    Provenance: path_info.py:404-417 (the exit-code law, the brief §1.0).
    """
    parser = build_parser()
    try:
        args = parser.parse_args(argv)
        args.func(args)
    except ThreePartRefusalError as refusal:
        print(
            f"REFUSED — Expected: {refusal.expected}\n"
            f"         Found: {refusal.found}\n"
            f"         Next-action: {refusal.next_action}",
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
