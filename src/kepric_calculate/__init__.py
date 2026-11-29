"""The kepric_calculate package — the public surface (the version and the CLI front).

Purpose: the kepric_calculate package's public surface — the version and the CLI front.
Refuses when: never — the declarative surface; the engine's own refusals ride at the call.
Re-run: n/a — the package's files hand-owned at this tree, the canonical public home, never
cycle-generated.
Touches: nothing — declarative.
Provenance: the release effort's port — the engine verbatim from hikari's engine via the
emission's byte-identical local view, the PASS 35/35 receipt's chain;
Q-package-organization's src-layout ruling.
"""

from .engine import __version__, main

__all__ = ["__version__", "main"]
