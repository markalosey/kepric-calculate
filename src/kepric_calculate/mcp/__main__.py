"""The -m entry — python -m kepric_calculate.mcp serves the 30 tools over stdio.

Purpose: the -m entry — python -m kepric_calculate.mcp serves the 30 tools over stdio through
serve.main.
Refuses when: the ouncemcp extra absent — the doctrine refusal through serve's guard.
Re-run: python -m kepric_calculate.mcp.
Touches: serve.main — the seam's entry.
Provenance: the design's both-forms convention.
"""

import sys

from .serve import main

if __name__ == "__main__":
    sys.exit(main())
