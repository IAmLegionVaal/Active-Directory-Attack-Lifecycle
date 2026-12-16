"""Offline teaching heuristic for synthetic, normalized AD event records."""
from __future__ import annotations
import argparse
from collections import defaultdict
from datetime import datetime, timezone
import json
from pathlib import Path
import sys
from typing import Any


def analyze(events: list[dict[str, Any]], threshold: int = 3) -> list[dict[str, Any]]:
    if threshold < 1:
        raise ValueError("threshold must be positive")
    signals: list[dict[str, Any]] = []
    buckets: dict[tuple[str, str, str], set[str]] = defaultdict(set)
    for event in events:
        if not isinstance(event, dict) or event.get("synthetic") is not True:
            raise ValueError("only synthetic event records are accepted")
        event_id = event.get("event_id")
        if not isinstance(event_id, int) or isinstance(event_id, bool):
            raise ValueError("event_id must be an integer")
        timestamp = datetime.fromisoformat(event["timestamp"].replace("Z", "+00:00"))
        if timestamp.tzinfo is None:
            raise ValueError("timestamp must include timezone")
        minute = timestamp.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%MZ")
        if event_id == 5145 and event.get("classified_backup") is True and event.get("identity_class") in {"anonymous", "guest"} and event.get("result") == "allowed":
            signals.append({"signal": "unexpected_backup_access_check", "record": event.get("record"), "assessment": "review access; not proof of data exfiltration"})
        if event_id == 4769 and event.get("encryption") == "0x17" and event.get("result") == "success":
            key = (minute, event["client"], event["account"])
            buckets[key].add(event["service"])
        if event_id == 4625 and event.get("authentication") == "Kerberos":
            signals.append({"signal": "failed_kerberos_logon", "record": event.get("record"), "assessment": "failure only; forgery and execution not established"})
    for (minute, client, account), services in buckets.items():
        if len(services) >= threshold:
            signals.append({"signal": "rc4_service_diversity", "minute": minute, "client": client, "account": account, "distinct_services": len(services), "assessment": "investigate against baseline; not proof of Kerberoasting"})
    return signals


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fixture", type=Path)
    parser.add_argument("--threshold", type=int, default=3)
    args = parser.parse_args()
    try:
        events = json.loads(args.fixture.read_text(encoding="utf-8"))
        if not isinstance(events, list):
            raise ValueError("fixture must be a JSON list")
        print(json.dumps(analyze(events, args.threshold), indent=2))
        return 0
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
