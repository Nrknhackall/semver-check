"""Parse and compare Semantic Versioning 2.0.0 values."""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass

_VERSION = re.compile(r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)(?:-([0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*))?(?:\+([0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*))?$")


@dataclass(frozen=True)
class Version:
    major: int
    minor: int
    patch: int
    prerelease: tuple[str, ...] = ()
    build: tuple[str, ...] = ()


def parse_version(value: str) -> Version:
    match = _VERSION.fullmatch(value)
    if not match:
        raise ValueError(f"invalid SemVer version: {value!r}")
    prerelease = tuple(match.group(4).split(".")) if match.group(4) else ()
    if any(identifier.isdigit() and len(identifier) > 1 and identifier.startswith("0") for identifier in prerelease):
        raise ValueError(f"numeric prerelease identifiers cannot have leading zeroes: {value!r}")
    build = tuple(match.group(5).split(".")) if match.group(5) else ()
    return Version(int(match.group(1)), int(match.group(2)), int(match.group(3)), prerelease, build)


def compare(left: Version, right: Version) -> int:
    core_left = (left.major, left.minor, left.patch)
    core_right = (right.major, right.minor, right.patch)
    if core_left != core_right:
        return 1 if core_left > core_right else -1
    if not left.prerelease and not right.prerelease:
        return 0
    if not left.prerelease:
        return 1
    if not right.prerelease:
        return -1
    for a, b in zip(left.prerelease, right.prerelease):
        if a == b:
            continue
        a_numeric, b_numeric = a.isdigit(), b.isdigit()
        if a_numeric and b_numeric:
            return 1 if int(a) > int(b) else -1
        if a_numeric != b_numeric:
            return -1 if a_numeric else 1
        return 1 if a > b else -1
    if len(left.prerelease) == len(right.prerelease):
        return 0
    return 1 if len(left.prerelease) > len(right.prerelease) else -1


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Compare two Semantic Versioning 2.0.0 values.")
    parser.add_argument("left", help="left SemVer value")
    parser.add_argument("right", help="right SemVer value")
    args = parser.parse_args(argv)
    try:
        left = parse_version(args.left)
        right = parse_version(args.right)
    except ValueError as exc:
        print(f"semver-check: {exc}", file=sys.stderr)
        return 2
    result = compare(left, right)
    json.dump({"left": args.left, "right": args.right, "comparison": result, "relation": "<" if result < 0 else ">" if result > 0 else "="}, sys.stdout)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
