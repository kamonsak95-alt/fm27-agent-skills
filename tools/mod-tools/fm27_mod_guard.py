#!/usr/bin/env python3
"""FM27 Mod Backup, Rollback & Conflict Guard Prototype.

Read-only by default (`snapshot`, `diff`, `conflicts`). The `backup` subcommand
copies target files into a timestamped backup folder with SHA-256 checksums.
The `rollback` subcommand requires `--confirm-restore` and never modifies any
file unless explicitly invoked with a verified manifest.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def build_manifest(target: Path, extensions: tuple[str, ...] | None = None) -> dict:
    files: dict[str, dict] = {}
    for p in sorted(target.rglob("*")):
        if not p.is_file():
            continue
        if extensions and p.suffix.lower() not in extensions:
            continue
        rel = p.relative_to(target).as_posix()
        st = p.stat()
        files[rel] = {
            "size": st.st_size,
            "mtime_ns": st.st_mtime_ns,
            "sha256": sha256_file(p),
        }
    return {
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "root": str(target.resolve()),
        "file_count": len(files),
        "files": files,
    }


def cmd_snapshot(args: argparse.Namespace) -> int:
    target = args.target.resolve()
    if not target.exists():
        print(f"[ERROR] Target does not exist: {target}", file=sys.stderr)
        return 2
    exts = tuple(e.lower() if e.startswith(".") else f".{e.lower()}" for e in args.ext) if args.ext else None
    manifest = build_manifest(target, exts)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"[OK] Snapshot saved: {args.out} ({manifest['file_count']} files)")
    return 0


def cmd_diff(args: argparse.Namespace) -> int:
    old = json.loads(args.manifest.read_text(encoding="utf-8"))
    target = args.target.resolve()
    if not target.exists():
        print(f"[ERROR] Target does not exist: {target}", file=sys.stderr)
        return 2
    exts = tuple(e.lower() if e.startswith(".") else f".{e.lower()}" for e in args.ext) if args.ext else None
    new = build_manifest(target, exts)

    old_f, new_f = old["files"], new["files"]
    added = sorted(set(new_f) - set(old_f))
    removed = sorted(set(old_f) - set(new_f))
    modified = sorted(k for k in set(old_f) & set(new_f) if old_f[k]["sha256"] != new_f[k]["sha256"])

    print(f"=== FM27 Mod Diff ({target}) ===")
    print(f"Added    : {len(added)}")
    print(f"Removed  : {len(removed)}")
    print(f"Modified : {len(modified)}")
    for label, items in (("ADD", added), ("DEL", removed), ("MOD", modified)):
        for item in items[:15]:
            print(f"  [{label}] {item}")
    return 1 if (added or removed or modified) else 0


def cmd_backup(args: argparse.Namespace) -> int:
    target = args.target.resolve()
    if not target.exists():
        print(f"[ERROR] Target does not exist: {target}", file=sys.stderr)
        return 2
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    dest = args.backup_dir.resolve() / f"{target.name}_{stamp}"
    files_dir = dest / "files"
    files_dir.mkdir(parents=True, exist_ok=True)
    exts = tuple(e.lower() if e.startswith(".") else f".{e.lower()}" for e in args.ext) if args.ext else None
    manifest = build_manifest(target, exts)
    for rel in manifest["files"]:
        src = target / rel
        dst = files_dir / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
    manifest_path = dest / "manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"[OK] Backup created: {dest} ({manifest['file_count']} files)")
    print(f"[OK] Manifest      : {manifest_path}")
    return 0


def cmd_rollback(args: argparse.Namespace) -> int:
    backup_folder = args.backup_folder.resolve()
    manifest_path = backup_folder / "manifest.json"
    files_dir = backup_folder / "files"
    if not manifest_path.exists() or not files_dir.exists():
        print(f"[ERROR] Invalid backup folder: {backup_folder}", file=sys.stderr)
        return 2
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    target = args.target.resolve() if args.target else Path(manifest["root"])
    if not args.confirm_restore:
        print("[DRY-RUN] Pass --confirm-restore to actually copy files back.")
        print(f"  Would restore {manifest['file_count']} files from {files_dir} -> {target}")
        return 0
    for rel, meta in manifest["files"].items():
        src = files_dir / rel
        if not src.exists() or sha256_file(src) != meta["sha256"]:
            print(f"[ERROR] Backup integrity check failed for {rel}; aborting.", file=sys.stderr)
            return 3
    for rel in manifest["files"]:
        dst = target / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(files_dir / rel, dst)
    print(f"[OK] Restored {manifest['file_count']} verified files to {target}")
    return 0


def cmd_conflicts(args: argparse.Namespace) -> int:
    target = args.target.resolve()
    if not target.exists():
        print(f"[ERROR] Target does not exist: {target}", file=sys.stderr)
        return 2
    print(f"=== FM27 Mod Load-Order & Name Conflict Audit ({target}) ===")
    fmfs = sorted(target.rglob("*.fmf"), key=lambda p: p.name.lower())
    print(f".fmf files: {len(fmfs)}")
    for idx, p in enumerate(fmfs[:20], 1):
        print(f"  {idx:02d}. {p.relative_to(target)}")
    stem_map: dict[str, list[Path]] = defaultdict(list)
    for p in fmfs:
        stem_map[p.stem.lower()].append(p)
    collisions = {k: v for k, v in stem_map.items() if len(v) > 1}
    print(f"Duplicate .fmf stems: {len(collisions)}")
    for stem, paths in list(collisions.items())[:10]:
        print(f"  [COLLISION] {stem}: {[str(x.relative_to(target)) for x in paths]}")
    lncs = sorted(target.rglob("*.lnc"), key=lambda p: p.name.lower())
    print(f".lnc files: {len(lncs)}")
    for p in lncs[:10]:
        print(f"  - {p.relative_to(target)}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="FM27 Mod Guard (safe snapshot/backup/rollback/conflict utility)")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_snap = sub.add_parser("snapshot", help="Write SHA-256 manifest JSON (read-only)")
    p_snap.add_argument("target", type=Path)
    p_snap.add_argument("--out", type=Path, required=True)
    p_snap.add_argument("--ext", nargs="*", help="Optional extension filter, e.g. .fmf .lnc .uss")
    p_snap.set_defaults(func=cmd_snapshot)

    p_diff = sub.add_parser("diff", help="Compare folder against manifest JSON (read-only)")
    p_diff.add_argument("target", type=Path)
    p_diff.add_argument("--manifest", type=Path, required=True)
    p_diff.add_argument("--ext", nargs="*")
    p_diff.set_defaults(func=cmd_diff)

    p_bkp = sub.add_parser("backup", help="Copy files into timestamped backup with SHA-256 manifest")
    p_bkp.add_argument("target", type=Path)
    p_bkp.add_argument("--backup-dir", type=Path, required=True)
    p_bkp.add_argument("--ext", nargs="*")
    p_bkp.set_defaults(func=cmd_backup)

    p_rb = sub.add_parser("rollback", help="Verify backup SHA-256 and restore (dry-run unless --confirm-restore)")
    p_rb.add_argument("backup_folder", type=Path)
    p_rb.add_argument("--target", type=Path, help="Optional override restore root")
    p_rb.add_argument("--confirm-restore", action="store_true")
    p_rb.set_defaults(func=cmd_rollback)

    p_cf = sub.add_parser("conflicts", help="Check .fmf/.lnc load order and stem collisions (read-only)")
    p_cf.add_argument("target", type=Path)
    p_cf.set_defaults(func=cmd_conflicts)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
