"""Enumerate private metadata for retirement review; never read bodies or approve deletion."""

from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime
import json
import os
from pathlib import Path
import stat
import sys


def is_boundary(info: os.stat_result) -> bool:
    return stat.S_ISLNK(info.st_mode) or bool(
        getattr(info, "st_file_attributes", 0)
        & getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0x400)
    )


def plain_ancestors(path: Path) -> None:
    for candidate in reversed((path, *path.parents)):
        if is_boundary(candidate.lstat()):
            raise ValueError(f"Link/reparse ancestor is not allowed: {candidate}")


def scan(root: Path) -> dict:
    root = Path(os.path.abspath(root))
    plain_ancestors(root)
    if not stat.S_ISDIR(root.lstat().st_mode):
        raise ValueError("Scan root must be a directory.")
    rows = []
    errors = []
    boundaries = []
    started = datetime.now().astimezone().isoformat()
    stack = [root]
    while stack:
        path = stack.pop()
        relative = str(path.relative_to(root)) if path != root else "."
        try:
            info = path.lstat()
            if is_boundary(info):
                kind = "boundary"
            elif stat.S_ISDIR(info.st_mode):
                kind = "directory"
            elif stat.S_ISREG(info.st_mode):
                kind = "file"
            else:
                kind = "special"
            rows.append({
                "path": relative, "kind": kind, "classification": "unreviewed",
                "logicalBytes": info.st_size if kind == "file" else 0,
                "mtimeNs": info.st_mtime_ns, "device": info.st_dev,
                "inode": info.st_ino, "links": info.st_nlink,
            })
            if kind in {"boundary", "special"}:
                boundaries.append(relative)
            elif kind == "directory":
                with os.scandir(path) as entries:
                    children = sorted((Path(entry.path) for entry in entries), reverse=True)
                stack.extend(children)
        except OSError as exc:
            errors.append({"path": relative, "operation": "enumerate", "errno": exc.errno})
    counts = dict(Counter(row["kind"] for row in rows))
    return {
        "schemaVersion": 1, "audience": "private metadata; do not publish",
        "root": str(root), "startedAt": started,
        "finishedAt": datetime.now().astimezone().isoformat(),
        "enumerationComplete": not errors,
        "snapshotAtomic": False, "contentReviewed": False,
        "deletionAuthorized": False, "counts": counts,
        "logicalBytes": sum(row["logicalBytes"] for row in rows),
        "entries": rows, "errors": errors, "boundaries": boundaries,
    }


def write_report(root: Path, output: Path, report: dict) -> None:
    root = Path(os.path.abspath(root))
    output = Path(os.path.abspath(output))
    plain_ancestors(output.parent)
    if output.is_relative_to(root):
        raise ValueError("Private output must be outside the scanned root.")
    with output.open("x", encoding="utf-8", newline="\n") as stream:
        json.dump(report, stream, indent=2, ensure_ascii=True)
        stream.write("\n")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    try:
        root = Path(os.path.abspath(args.root))
        output = Path(os.path.abspath(args.output))
        plain_ancestors(output.parent)
        if output.is_relative_to(root) or os.path.lexists(output):
            raise ValueError("Output must be new and outside the scanned root.")
        report = scan(root)
        write_report(root, output, report)
    except (OSError, ValueError) as exc:
        print(f"Inventory failed: {exc}", file=sys.stderr)
        return 2
    print(json.dumps({
        "output": str(output), "enumerationComplete": report["enumerationComplete"],
        "counts": report["counts"], "errors": len(report["errors"]),
        "boundaries": len(report["boundaries"]),
        "logicalBytes": report["logicalBytes"], "deletionAuthorized": False,
    }))
    return 0 if report["enumerationComplete"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
