# kepric-calculate — the lint wrapper's targets. The invocation contract is
# .opencode/tools/lint.ts (the wrapper's argv): check → make lint, typecheck →
# make typecheck — the target names come from the wrapper's argv, never assumed
# from prose.
#
# lint:       ruff over the WHOLE TREE (src/ + tests/ + the derived engines at
#             .opencode/scripts) — the scope widened by the collaborator's ruling
#             (amendment #86's rider, ruled 2026-11-28); the zero-findings bar;
#             the zero-ignore LAW stands (a lint ignore is a ruling, never a
#             convenience): ruff runs under the tree's [tool.ruff]
#             (pyproject.toml — line-length 120, the ruled select set, py311),
#             auto-discovered from the tree root.
# typecheck:  pyright over the [tool.pyright] include set (the same five engines)
#             — the 0/0/0 bar's config rides pyproject.toml, its strictness home.

.PHONY: lint typecheck

lint:
	uv run ruff check .

typecheck:
	uv run pyright
