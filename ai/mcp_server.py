"""Deprecated compatibility shim for ``python -m gameptagent.mcp``.

TODO: Remove this shim in v0.4.0 (track via follow-up deprecation issue).
"""
import sys

from gameptagent.mcp import main

if __name__ == "__main__":
    print(
        "Warning: ai/mcp_server.py is deprecated and will be removed in v0.4.0; "
        "use `python -m gameptagent.mcp` instead.",
        file=sys.stderr,
    )
    main()
