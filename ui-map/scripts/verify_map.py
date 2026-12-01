#!/usr/bin/env python3
"""Check a UI_MAP.md.

Reads every table row whose first cell is an ID like [2.1b] (and the older
"[3] Name -> path:line" lines), and checks:
  1. the file in the "File" column exists and the line number is inside it
  2. every ID drawn in an ASCII drawing is also in a table
  3. every ID in a table is drawn somewhere (warning only)
  4. asset paths in an "Asset" column exist (warning only)
  5. every animation tag drawn as ~A3 has a row in the animations table
     (first cell "~A3"), and every table tag is drawn (warning only)
"""
import argparse, re, sys
from pathlib import Path

ID = r"\d+(?:\.\d+)*[a-z]?"
ARROW = re.compile(rf"^\s*\[({ID})\]\s+(.+?)\s+(?:→|->)\s+(\S+?)(?::(\d+))?(?:\s+\(.*\))?\s*$")
TAG = re.compile(rf"\[({ID})\]")
ANIM = re.compile(r"~A(\d+)")
IDS_IN_CELL = re.compile(rf"\[({ID})\]")
PATH = re.compile(r"`?([\w@~./\\-]+\.\w{1,6})(?::(\d+))?`?")

def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]

def check_file(root, rel, ln, label, errors):
    f = root / rel
    if not f.is_file():
        errors.append(f"[{label}] file not found: {rel}")
        return
    if ln:
        n = len(f.read_text(encoding="utf-8", errors="ignore").splitlines())
        if int(ln) > n:
            errors.append(f"[{label}] line {ln} is past the end of {rel} ({n} lines)")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("map_file")
    ap.add_argument("--root", default=".")
    a = ap.parse_args()
    root = Path(a.root)
    lines = Path(a.map_file).read_text(encoding="utf-8").splitlines()

    ids, errors, warnings = set(), [], []
    anim_table = set()
    header, file_col, asset_col = None, None, None
    table_lines = set()

    for i, line in enumerate(lines):
        m = ARROW.match(line)
        if m:
            id_, _, path, ln = m.groups()
            ids.add(id_); table_lines.add(i)
            check_file(root, path, ln, id_, errors)
            continue
        if not line.lstrip().startswith("|"):
            header = None
            continue
        table_lines.add(i)
        c = cells(line)
        low = [x.lower() for x in c]
        if "file" in low and ("id" in low or "tag" in low):   # header row of an ID or animation table
            header = low
            file_col = low.index("file")
            asset_col = next((j for j, x in enumerate(low) if x.startswith("asset")), None)
            continue
        if header is None or not c:
            continue
        first = c[0]
        row_ids = IDS_IN_CELL.findall(first)
        row_anims = ANIM.findall(first)
        if not row_ids and not row_anims:
            continue
        ids.update(row_ids)
        anim_table.update(row_anims)
        id_ = row_ids[0] if row_ids else "~A" + row_anims[0]
        if file_col is not None and file_col < len(c):
            pm = PATH.search(c[file_col])
            if pm and c[file_col] not in ("-", ""):
                check_file(root, pm.group(1), pm.group(2), id_, errors)
        if asset_col is not None and asset_col < len(c):
            for pm in PATH.finditer(c[asset_col]):
                p = pm.group(1).lstrip("/")
                if not any((root / base / p).is_file() for base in ("", "public", "src", "static", "assets")):
                    warnings.append(f"[{id_}] asset not found (check by hand): {p}")

    drawn, drawn_anim = set(), set()
    for i, line in enumerate(lines):
        if i not in table_lines:
            drawn |= set(TAG.findall(line))
            drawn_anim |= set(ANIM.findall(line))

    for id_ in sorted(drawn - ids):
        errors.append(f"[{id_}] is drawn but missing from the tables")
    for id_ in sorted(ids - drawn):
        warnings.append(f"[{id_}] is in a table but not drawn anywhere")

    for t in sorted(drawn_anim - anim_table, key=int):
        errors.append(f"~A{t} is drawn but missing from the animations table")
    for t in sorted(anim_table - drawn_anim, key=int):
        warnings.append(f"~A{t} is in the animations table but not drawn anywhere")

    print(f"table entries: {len(ids)}   drawn IDs: {len(drawn)}")
    for w in warnings:
        print("  warning:", w)
    if errors:
        print("PROBLEMS:")
        for e in errors:
            print(" -", e)
        sys.exit(1)
    print("OK: files exist and every drawn ID is in a table")

if __name__ == "__main__":
    main()
