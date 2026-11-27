"""Common interface for operating-system-specific collectors."""

from __future__ import annotations

from typing import Protocol


class PlatformAdapter(Protocol):
    """Minimal contract implemented by each supported operating system."""

    platform_name: str

    def collect_basic_inventory(self) -> dict[str, str]:
        """Return a small, non-sensitive set of host metadata."""
