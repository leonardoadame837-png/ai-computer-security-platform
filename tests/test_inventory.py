from acsp.platforms import collect_inventory, get_platform_name


def test_inventory_contains_minimum_fields():
    inventory = collect_inventory()
    assert inventory["platform"]
    assert inventory["architecture"]
    assert inventory["python_version"]
    assert get_platform_name() in {"Windows", "macOS", "Linux", "Unsupported"}


def test_inventory_does_not_include_sensitive_fields():
    inventory = collect_inventory()
    forbidden = {"password", "credential", "browser_history", "document_contents", "screen_capture"}
    assert forbidden.isdisjoint(inventory.keys())
