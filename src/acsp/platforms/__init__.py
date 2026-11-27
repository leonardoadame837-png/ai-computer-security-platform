"""Operating-system adapter selection."""

import sys

from acsp.platforms.common import collect_basic_inventory


def get_platform_name() -> str:
    if sys.platform.startswith("win"):
        return "Windows"
    if sys.platform == "darwin":
        return "macOS"
    if sys.platform.startswith("linux"):
        return "Linux"
    return "Unsupported"


def collect_inventory() -> dict[str, str]:
    """Dispatch to the portable baseline collector for the current OS."""
    name = get_platform_name()
    if name == "Unsupported":
        raise RuntimeError(f"Unsupported operating system: {sys.platform}")
    return collect_basic_inventory()
