# The conventions corpus — Q-package-organization's research evidence

<!-- Authored by shinko (the convenor's carried research), 2026-11-27. THE LIMIT NAMED (FR-MEM-0009): the web leg dark this sitting (TAVILY_API_KEY + CONTEXT7_API_KEY absent from the environment) — the canon below is priced at seat knowledge, UNVERIFIED EXTERNALLY this sitting; the conventions are settled knowledge, but the external verification + the PyPI name check ride the collaborator's hand at the next sitting or after the cure. -->

## The method (ruled by the ask)
The world of conventions and best practice determines the outcome. The collaborator's impression (a src/ layout) is DATA priced against the canon — never a ruling. The genuinely-open points (the floor, the harness relationship, the name's availability) are flagged for the collaborator's rulings with recommendations paired.

## 1. The src layout vs the flat layout
THE CANON: the src layout — the package at `src/<import_name>/`, the tests at the repository root — is the modern consensus for NEW packages. The advantages: import isolation (the package importable only from the installed environment; the repo root's cwd never leaks onto sys.path, killing the test-the-wrong-copy class); the repo/wheel parity (tests run against the INSTALLED artifact, catching packaging gaps before any upload); clean build boundaries. The recommenders: the Python Packaging User Guide's modern layout guidance, pytest's "Good Integration Practices" (the src layout its explicit recommendation), the scientific-python project guides, the practitioner canon. The flat layout remains legal (many major packages are flat) but is the legacy form; the new-package default is src. THE COLLABORATOR'S IMPRESSION ALIGNS WITH THE CONSENSUS — with one convention-forced correction: the directory inside src/ carries the IMPORT name (underscored), never the dist name (hyphenated); Python identifiers reject hyphens.

## 2. The dist name vs the import name (PEP 503)
PyPI normalizes `-`, `_`, `.` as equivalent in project names. The dist name: `kepric-calculate` (the display name at PyPI). The import name: `kepric_calculate`. The directory: `src/kepric_calculate/`. The import: `import kepric_calculate`.

## 3. PEP 621's [project] table
Required: name (the dist name), version. Recommended: description (the goal line's first clause), readme, requires-python (the floor — §7), license (the PEP 639 SPDX-expression form: `license = "MIT"`, `license-files = ["LICENSE"]`), authors, classifiers, urls, keywords. `dependencies` is present-and-EMPTY — the zero-dependency law is the package's identity, carried explicitly. Version: `0.1.0` the conventional first release (PEP 440).

## 4. The build backend
hatchling — the modern default for new packages: uv-native (the tree already runs uv), light, PEP 621-first, first-class src support (`[tool.hatch.build.targets.wheel] packages = ["src/kepric_calculate"]`). setuptools: the legacy giant (heavier config, the legacy shadows). flit-core: the minimal pure-Python option. THE RECOMMENDATION: hatchling.

## 5. The entry points
Both forms are conventional and cost nothing together: `[project.scripts] kepric-calculate = "kepric_calculate.__main__:main"` (the console script) + `python -m kepric_calculate` (the `__main__.py` module form). The engine's existing `main()` (argparse, 30 subcommands) is the CLI front — the port is verbatim, `__main__.py` imports and calls it.

## 6. PEP 561 py.typed
The engine is typed (pyright strict 0/0/0) — ship the `py.typed` marker inside the package so consumers' checkers see the types. Conventional for typed libraries; omitting it makes the package effectively untyped to its consumers.

## 7. The requires-python floor (late 2026) — A RULING POINT
The calendar: 3.8 EOL 2024-10; 3.9 EOL 2025-10; 3.10 EOL 2026-10 (last month); 3.11 security-only to 2027-10; 3.12 security to 2028-10; 3.13/3.14 the current line. THE CONVENTION: declare the floor you TEST (requires-python = the CI matrix's oldest member). The engine's syntax is 3.8-compatible (the birth's floor-3.8 guard was the TOOLS floor; the code runs anywhere) — but claiming an untested floor is the bad practice the src-layout discipline rejects. The options: (a) `>=3.11` — the oldest still-supported release, the matrix {3.11, 3.12, 3.13, 3.14}; (b) `>=3.10` — just EOL'd, questionable; (c) a wide untested floor — rejected by convention. THE RECOMMENDATION: (a). The floor is the collaborator's ruling (the birth's floor-3.8 guard absorbed and re-judged here).

## 8. The tests layout
`tests/` at the repository root (never inside src/); pytest the runner; the 87-row KAT ports verbatim to `tests/`. The sdist carries the tests (the downstream courtesy); the wheel never does.

## 9. The distributions' contents
The wheel: the package alone (`kepric_calculate/` + `py.typed`). The sdist: the package + README + LICENSE + tests. EXCLUDED from both: `.plans/` (the record home), `.opencode/` (the harness), `.github/`, the dev tooling, the store. Hatch's defaults plus explicit excludes for the tree's own directories.

## 10. The CI
GitHub Actions; the matrix over the supported Pythons (the floor ruling's set); the jobs: the KAT via pytest (THE gate, per the birth's ruling), the lint (ruff), the typecheck (pyright, the 0/0/0 bar). Light for a small pure library: one workflow, the test matrix + the two static jobs.

## 11. The README and the LICENSE
The README leads with the trace-line law (the birth's ruling) + a quickstart (the console form, the -m form, one trace line shown verbatim). The LICENSE: MIT present on disk (copyright 2026 Mark A Losey) — the re-judgment confirms or changes it; the PEP 639 expression carries whichever stands.

## 12. The harness relationship — THE FAMILY'S FORK (named, never decided by the conventions)
The port lands at `src/kepric_calculate/` (canonical for the PACKAGE); the `.opencode/scripts/` derived views stand (regenerating from hikari per the derived-view law). The options: (A) both homes stand, the drift named — the wrappers unchanged, zero harness motion; (B) the tree's wrappers re-point to the package (`uv run python -m kepric_calculate`) — the session surface rides the ported engine, the `.opencode/scripts/*.py` engine copies retiring from the emission at hikari's adapter re-run (the family ask); (C) the inversion — hikari's engine derives FROM this package (the canonical home moves; hikari's own ruling, never unilateral). THE RECOMMENDATION: (A) now + the (B) ask carried to hikari's lane; (C) hikari's own future. THE DRIFT GUARD under (A): the port is verbatim NOW; the re-emission may change `.opencode/scripts/` later — the KAT at both homes keeps the drift visible.

## The absorbed riders (composing with the [project] table in the same edit)
- The uv.lock rider: the lock's resolution re-fires at the floor ruling (the lock currently resolves at uv's own >=3.13 default) — a collaborator hand (the no-shell law; `uv lock` is not a wrapper target).
- The ruff (a) arm: `[tool.ruff]` composes at the pyproject (the adjudication's ruled bytes: line-length 120; the select set E/F/I/N/UP/B/SIM/RUF; target-version derived from the floor) — the 12 config-delta findings resolving by config, the zero-ignore law held.
- The [tool.pyright] re-target: the 0/0/0 bar extends over `src/` (the package joins `.opencode/scripts/` as the typed surfaces).

## The named hands (the collaborator's, never a seat's)
- The PyPI name check: `pypi.org/pypi/kepric-calculate/json` (one URL — a 404 confirms the name free; the same for `kepric` alone if the short form is wanted).
- The web-leg cure: the API keys (FR-MEM-0009) — then the external verification of this corpus re-fires.
- The floor ruling + the harness-fork ruling + the name ruling — the three rulings the proposal routes.
