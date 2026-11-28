"""The -m entry — python -m kepric_calculate runs the CLI.

Purpose: the -m entry — python -m kepric_calculate runs the CLI, the exit code the engine's own.
Refuses when: the engine's refusals ride through verbatim — the doctrine block the only error shape.
Re-run: python -m kepric_calculate <op> --flags.
Touches: the engine's main.
Provenance: the port.
"""

import sys

from .engine import main

if __name__ == "__main__":
    sys.exit(main())
