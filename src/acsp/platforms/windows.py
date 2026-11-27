"""Windows adapter. Milestone 1 intentionally uses portable metadata only."""

from acsp.platforms.common import collect_basic_inventory


class WindowsAdapter:
    platform_name = "Windows"

    def collect_basic_inventory(self) -> dict[str, str]:
        return collect_basic_inventory()
