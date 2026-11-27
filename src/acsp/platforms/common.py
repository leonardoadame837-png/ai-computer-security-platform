"""Cross-platform, standard-library-only host inventory."""

from __future__ import annotations

import platform
import sys


def collect_basic_inventory() -> dict[str, str]:
    """Collect basic host metadata without reading user documents or secrets."""
    system = platform.system() or "Unknown"
    return {
        "platform": system,
        "platform_release": platform.release() or "Unknown",
        "platform_version": platform.version() or "Unknown",
        "architecture": platform.machine() or "Unknown",
        "python_version": platform.python_version(),
        "python_implementation": platform.python_implementation(),
        "runtime": sys.implementation.name,
    }
