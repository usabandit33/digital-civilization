#!/usr/bin/env python3
"""Read-only audit of filesystem permission modes."""
from __future__ import annotations
import argparse, json, os, stat
from pathlib import Path
from typing import Iterable

DEFAULT_EXCLUDES = (".git", "__pycache__")

def mode_flags(mode: int) -> list[str]:
    flags = []
    if mode & stat.S_IWOTH: flags.append("world_writable")
    if mode & stat.S_IWGRP: flags.append("group_writable")
    if mode & stat.S_ISUID: flags.append("setuid")
    if mode & stat.S_ISGID: flags.append("setgid")
    if mode & stat.S_ISVTX: flags.append("sticky")
    return flags

def iter_paths(root: Path, max_depth: int | None, excludes: Iterable[str]):
    excluded = set(excludes)
    root = root.resolve()
    yield root
    for current, dirs, names in os.walk(root, topdown=True, followlinks=False):
        current_path = Path(current)
        dirs[:] = [name for name in dirs if name not in excluded and not (current_path / name).is_symlink()]
        for path in [current_path / name for name in dirs + names]:
            if max_depth is None or len(path.relative_to(root).parts) <= max_depth:
                yield path

def audit(root: Path, max_depth: int | None = None, excludes: Iterable[str] = DEFAULT_EXCLUDES) -> dict:
    findings, errors, scanned = [], [], 0
    for path in iter_paths(root, max_depth, excludes):
        try: info = path.lstat()
        except OSError as exc:
            errors.append({"path": str(path), "error": type(exc).__name__}); continue
        scanned += 1
        flags = mode_flags(info.st_mode)
        if flags:
            findings.append({"path": str(path.relative_to(root)),
                             "type": "directory" if stat.S_ISDIR(info.st_mode) else "file" if stat.S_ISREG(info.st_mode) else "other",
                             "mode": stat.S_IMODE(info.st_mode),
                             "mode_octal": format(stat.S_IMODE(info.st_mode), "04o"),
                             "flags": flags})
    return {"ok": not findings and not errors, "root": str(root), "scanned": scanned, "findings": findings, "errors": errors}

def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Report risky filesystem permission modes without changing files.")
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--max-depth", type=int, default=None)
    parser.add_argument("--exclude", action="append", default=None)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    root = Path(args.root)
    result = audit(root, args.max_depth, tuple(args.exclude) if args.exclude is not None else DEFAULT_EXCLUDES) if root.is_dir() else {"ok": False, "root": str(root), "scanned": 0, "findings": [], "errors": [{"path": str(root), "error": "not_a_directory"}]}
    if args.json: print(json.dumps(result, indent=2, sort_keys=True))
    else:
        print(f"Permissions audit: {result['root']}")
        print(f"Scanned: {result['scanned']}")
        for finding in result["findings"]: print(f"FLAG {finding['mode_octal']} {finding['path']}: {', '.join(finding['flags'])}")
        for error in result["errors"]: print(f"ERROR {error['path']}: {error['error']}")
        print("Overall: " + ("CLEAN" if result["ok"] else "REVIEW"))
    return 0 if result["ok"] else 1

if __name__ == "__main__":
    raise SystemExit(main())
