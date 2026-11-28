# SemVer Check

Parse and compare two Semantic Versioning 2.0.0 values locally. Core numeric components and prerelease identifiers follow SemVer precedence; build metadata is ignored during comparison.

## Requirements

- Python 3.11 or later
- No dependencies or network access

## Usage

```powershell
py semver_check.py 1.2.0-rc.1 1.2.0
```

The JSON result contains `comparison` (`-1`, `0`, or `1`) and a relation string. Invalid versions return exit code `2`. A leading `v` is not accepted; pass the version value without a prefix.

## Tests

```powershell
py -3.12 -m unittest discover -s tests -v
py -3.11 -m unittest discover -s tests -v
```
