#!/usr/bin/env python3
"""Check that every active requirement in specs/features has at least one test.

Requirements are headings like `### REQ-001: Title` followed by a `Status:` line.
Tests reference a requirement by containing its ID (e.g. in the test name).
Runs with the standard library only, so CI needs no extra setup.

Exit code 1 if an active requirement has no test (unless `Verifikation: manual`).
Unknown or deprecated IDs referenced from tests are reported as warnings.
"""
import argparse
import re
import sys
from pathlib import Path

REQ_HEADING = re.compile(r"^#{2,4}\s+(REQ-\d+)\b")
STATUS = re.compile(r"^\s*Status:\s*(\w+)", re.IGNORECASE)
MANUAL = re.compile(r"^\s*Verifikation:\s*manual", re.IGNORECASE)
REQ_REF = re.compile(r"\bREQ-\d+\b")
TEST_SUFFIXES = {".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs", ".py", ".go", ".java", ".kt", ".cs", ".rb", ".rs"}


def parse_specs(spec_dir: Path):
    reqs = {}  # id -> dict(status, manual, file)
    duplicates = []
    for path in sorted(spec_dir.rglob("*.md")):
        current = None
        for line in path.read_text(encoding="utf-8").splitlines():
            m = REQ_HEADING.match(line)
            if m:
                current = m.group(1)
                if current in reqs:
                    duplicates.append((current, path))
                reqs[current] = {"status": "active", "manual": False, "file": path}
                continue
            if current is None:
                continue
            if line.startswith("#"):
                current = None
                continue
            s = STATUS.match(line)
            if s:
                reqs[current]["status"] = s.group(1).lower()
            if MANUAL.match(line):
                reqs[current]["manual"] = True
    return reqs, duplicates


def collect_test_refs(test_dirs):
    refs = {}  # id -> set of files
    for d in test_dirs:
        if not d.exists():
            continue
        for path in d.rglob("*"):
            if path.is_file() and path.suffix in TEST_SUFFIXES and "node_modules" not in path.parts:
                for rid in REQ_REF.findall(path.read_text(encoding="utf-8", errors="ignore")):
                    refs.setdefault(rid, set()).add(path)
    return refs


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--specs", default="specs/features")
    ap.add_argument("--tests", nargs="+", default=["tests", "src"])
    args = ap.parse_args()

    reqs, duplicates = parse_specs(Path(args.specs))
    refs = collect_test_refs([Path(t) for t in args.tests])

    errors, warnings = [], []
    for rid, path in duplicates:
        errors.append(f"{rid} ist mehrfach definiert (u. a. in {path})")
    for rid, info in sorted(reqs.items()):
        if info["status"] != "active":
            continue
        if rid not in refs:
            if info["manual"]:
                warnings.append(f"{rid} wird nur manuell verifiziert ({info['file']})")
            else:
                errors.append(f"{rid} hat keinen Test ({info['file']})")
    for rid, files in sorted(refs.items()):
        if rid not in reqs:
            warnings.append(f"{rid} wird in Tests referenziert, steht aber in keiner Spec: {sorted(map(str, files))}")
        elif reqs[rid]["status"] == "deprecated":
            warnings.append(f"{rid} ist deprecated, wird aber noch getestet: {sorted(map(str, files))}")

    active = sum(1 for i in reqs.values() if i["status"] == "active")
    covered = sum(1 for r, i in reqs.items() if i["status"] == "active" and r in refs)
    print(f"Requirements aktiv: {active}, mit Test: {covered}")
    for w in warnings:
        print(f"WARNUNG: {w}")
    for e in errors:
        print(f"FEHLER: {e}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
