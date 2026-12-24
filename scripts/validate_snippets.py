#!/usr/bin/env python3
"""Validate the extension's snippet files.

Checks:
- package.json parses and every contributes.snippets path exists
- each snippet file parses as JSON
- every snippet has prefix, body and description
- body is a string or a list of strings
- no duplicate prefixes within a snippet file

Exits nonzero on any failure. Run from the repo root:
    python3 scripts/validate_snippets.py
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def fail(errors, message):
    errors.append(message)


def main():
    errors = []

    pkg_path = ROOT / "package.json"
    try:
        pkg = json.loads(pkg_path.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001 - report any parse failure
        print(f"FAIL: package.json does not parse: {exc}")
        return 1

    contributions = pkg.get("contributes", {}).get("snippets", [])
    if not contributions:
        fail(errors, "package.json has no contributes.snippets entries")

    total = 0
    for entry in contributions:
        rel = entry.get("path", "")
        path = (ROOT / rel).resolve()
        if not path.is_file():
            fail(errors, f"contributes.snippets path does not exist: {rel}")
            continue
        try:
            snippets = json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:  # noqa: BLE001
            fail(errors, f"{rel} does not parse as JSON: {exc}")
            continue
        if not isinstance(snippets, dict) or not snippets:
            fail(errors, f"{rel} must be a non-empty object of snippets")
            continue

        seen_prefixes = {}
        for name, snippet in snippets.items():
            total += 1
            if not isinstance(snippet, dict):
                fail(errors, f"{rel}: '{name}' is not an object")
                continue
            for field in ("prefix", "body", "description"):
                if field not in snippet:
                    fail(errors, f"{rel}: '{name}' is missing '{field}'")
            prefix = snippet.get("prefix")
            prefixes = prefix if isinstance(prefix, list) else [prefix]
            for p in prefixes:
                if not isinstance(p, str) or not p.strip():
                    fail(errors, f"{rel}: '{name}' has an invalid prefix {p!r}")
                elif p in seen_prefixes:
                    fail(
                        errors,
                        f"{rel}: duplicate prefix '{p}' "
                        f"('{seen_prefixes[p]}' and '{name}')",
                    )
                else:
                    seen_prefixes[p] = name
            body = snippet.get("body")
            if isinstance(body, list):
                if not body or not all(isinstance(line, str) for line in body):
                    fail(errors, f"{rel}: '{name}' body must be a non-empty list of strings")
            elif not isinstance(body, str) or not body:
                fail(errors, f"{rel}: '{name}' body must be a string or list of strings")

    if errors:
        for error in errors:
            print(f"FAIL: {error}")
        print(f"{len(errors)} error(s) found.")
        return 1

    print(f"OK: {total} snippet(s) valid across {len(contributions)} file(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
