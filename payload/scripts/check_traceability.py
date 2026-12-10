#!/usr/bin/env python3
"""Check that every active requirement in specs/features has at least one test.

Stack-independent: requirements are Markdown headings like `### REQ-001: Title`
followed by a `Status:` line. A test references a requirement by containing its ID
(e.g. in the test name). Test files are found by name, in any language:
a path component containing `test`/`tests`/`spec` as a word (test_x.py, x_test.go,
x.test.ts, x.spec.js, __tests__/, tests/, spec/) or a CamelCase `Test`
(FooTest.kt, androidTest/). Use --tests to name test directories explicitly instead.

Exit code 1 if an active requirement has no test (unless `Verifikation: manual`).
Uses the standard library only.
"""
import argparse
import re
import sys
from pathlib import Path

REQ_HEADING = re.compile(r"^#{2,4}\s+(REQ-\d+)\b")
STATUS = re.compile(r"^\s*Status:\s*(\w+)", re.IGNORECASE)
MANUAL = re.compile(r"^\s*Verifikation:\s*manual", re.IGNORECASE)
REQ_REF = re.compile(r"\bREQ-\d+\b")
TEST_NAME = re.compile(r"(?<![a-z])(tests?|spec)(?![a-z])|Test")
SKIP_DIRS = {".git", "specs", "node_modules", "build", "dist", "target", "out", "vendor",
             ".gradle", ".venv", "venv", "__pycache__", ".idea", ".github", ".claude"}
MAX_BYTES = 2_000_000


def parse_specs(spec_dir: Path):
    reqs, duplicates = {}, []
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


def is_test_path(rel: Path) -> bool:
    return any(TEST_NAME.search(part) for part in rel.parts)


def iter_files(root: Path, explicit_dirs):
    if explicit_dirs:
        for d in explicit_dirs:
            if d.exists():
                yield from (p for p in d.rglob("*") if p.is_file())
        return
    for p in root.rglob("*"):
        rel = p.relative_to(root)
        if any(part in SKIP_DIRS for part in rel.parts[:-1]) or not p.is_file():
            continue
        if is_test_path(rel):
            yield p


def collect_test_refs(root: Path, explicit_dirs):
    refs = {}
    for path in iter_files(root, explicit_dirs):
        if path.stat().st_size > MAX_BYTES:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue  # binary or unreadable
        for rid in REQ_REF.findall(text):
            refs.setdefault(rid, set()).add(path)
    return refs


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=".")
    ap.add_argument("--specs", default="specs/features")
    ap.add_argument("--tests", nargs="*", default=None, help="Testverzeichnisse statt Namenserkennung")
    args = ap.parse_args()

    root = Path(args.root)
    reqs, duplicates = parse_specs(root / args.specs)
    refs = collect_test_refs(root, [root / t for t in args.tests] if args.tests else None)

    errors, warnings = [], []
    for rid, path in duplicates:
        errors.append(f"{rid} ist mehrfach definiert (u. a. in {path})")
    for rid, info in sorted(reqs.items()):
        if info["status"] != "active" or rid in refs:
            continue
        if info["manual"]:
            warnings.append(f"{rid} wird nur manuell verifiziert ({info['file']})")
        else:
            errors.append(f"{rid} hat keinen Test ({info['file']})")
    for rid, files in sorted(refs.items()):
        names = sorted(str(f) for f in files)
        if rid not in reqs:
            warnings.append(f"{rid} wird in Tests referenziert, steht aber in keiner Spec: {names}")
        elif reqs[rid]["status"] == "deprecated":
            warnings.append(f"{rid} ist deprecated, wird aber noch getestet: {names}")

    active = [r for r, i in reqs.items() if i["status"] == "active"]
    print(f"Requirements aktiv: {len(active)}, mit Test: {sum(1 for r in active if r in refs)}")
    for w in warnings:
        print(f"WARNUNG: {w}")
    for e in errors:
        print(f"FEHLER: {e}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
