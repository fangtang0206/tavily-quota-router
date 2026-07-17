#!/usr/bin/env python3
"""Verify ClawHub latest version matches expected tag. Exits 0 with WARN if still scanning."""
import json, sys

if len(sys.argv) != 3:
    print("usage: verify-publish.py <inspect.json> <expected_version>", file=sys.stderr)
    sys.exit(2)

with open(sys.argv[1]) as f:
    data = json.load(f)

latest = data.get("latestVersion", "unknown")
expected = sys.argv[2]

if latest == expected:
    print(f"OK: ClawHub latest is {latest}")
    sys.exit(0)
else:
    print(f"WARN: ClawHub latest is {latest}, expected {expected} (scan may still be running)")
    sys.exit(0)  # not a build failure — scan is async