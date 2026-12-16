"""Demonstrate attribute recognition with fixed, non-secret XML fixtures."""
from __future__ import annotations

import json
import xml.etree.ElementTree as ET

FIXTURES: dict[str, str] = {
    "present": '<Groups><User><Properties cpassword="SYNTHETIC-NOT-A-PASSWORD"/></User></Groups>',
    "absent": '<Groups><User><Properties userName="lab-example"/></User></Groups>',
    "empty": '<Groups><User><Properties cpassword=""/></User></Groups>',
}


def check_fixture(name: str = "present") -> dict[str, bool | int]:
    if name not in FIXTURES:
        raise ValueError("unknown embedded fixture")
    root = ET.fromstring(FIXTURES[name])
    count = sum(bool(element.attrib.get("cpassword", "").strip()) for element in root.iter())
    return {"legacy_password_attribute_present": count > 0, "count": count}


if __name__ == "__main__":
    print(json.dumps(check_fixture(), indent=2))
