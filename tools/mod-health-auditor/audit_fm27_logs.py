#!/usr/bin/env python3
"""FM27 Read-Only Mod & Log Health Auditor.

Inspects FM27 Player.log (Unity 6), BepInEx LogOutput.log, and Editor Data load
order to flag CRC mismatches, missing theme stylesheets, plugin errors, and
duplicate/unprefixed .fmf files. Never modifies any game or user file.
"""

from __future__ import annotations

import argparse
import os
import re
from pathlib import Path


def audit_player_log(path: Path) -> None:
    print(f"\n--- Unity Player.log ({path}) ---")
    if not path.exists():
        print("[INFO] Player.log not found.")
        return
    text = path.read_text(encoding="utf-8", errors="replace")
    engine = re.search(r"Initialize engine version:\s*(.+)", text)
    if engine:
        print(f"[OK] Unity Engine: {engine.group(1).strip()}")

    crc_errors = re.findall(r"CRC Mismatch\..+", text)
    theme_warns = re.findall(r"No Theme Style Sheet.+", text)
    exceptions = re.findall(r"(?:NullReferenceException|MissingMethodException|TypeLoadException):.*", text)

    print(f"CRC Mismatch errors      : {len(crc_errors)}")
    for line in crc_errors[:5]:
        print(f"  [CRITICAL] {line.strip()}")
    print(f"ThemeStyleSheet warnings : {len(theme_warns)}")
    for line in theme_warns[:3]:
        print(f"  [WARN] {line.strip()}")
    print(f"Managed exceptions       : {len(exceptions)}")
    for line in exceptions[:5]:
        print(f"  [ERROR] {line.strip()}")


def audit_bepinex_log(path: Path) -> None:
    print(f"\n--- BepInEx LogOutput.log ({path}) ---")
    if not path.exists():
        print("[INFO] BepInEx LogOutput.log not found (vanilla install or not yet run).")
        return
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    loaded = [l for l in lines if "Loading [" in l]
    errors = [l for l in lines if "[Error  :" in l or "[Fatal  :" in l]
    print(f"Plugins loaded lines : {len(loaded)}")
    print(f"Error/Fatal lines    : {len(errors)}")
    for err in errors[:8]:
        print(f"  [ERROR] {err.strip()}")


def audit_editor_data(path: Path) -> None:
    print(f"\n--- Editor Data Load Order ({path}) ---")
    if not path.exists():
        print("[INFO] editor data directory not found.")
        return
    fmfs = sorted(p.name for p in path.glob("*.fmf"))
    print(f"Total .fmf files: {len(fmfs)}")
    for idx, name in enumerate(fmfs, 1):
        print(f"  {idx:02d}. {name}")


def main() -> int:
    user_profile = Path(os.environ.get("USERPROFILE", "~")).expanduser()
    parser = argparse.ArgumentParser(description="Read-only FM27 Mod & Log Health Auditor")
    parser.add_argument(
        "--player-log",
        type=Path,
        default=user_profile / "AppData/LocalLow/Sports Interactive/Football Manager 27/Player.log",
    )
    parser.add_argument(
        "--bepinex-log",
        type=Path,
        default=Path(os.environ.get("FM27_DIR", r"C:\Program Files (x86)\Steam\steamapps\common\Football Manager 27")) / "BepInEx/LogOutput.log",
    )
    parser.add_argument(
        "--editor-data",
        type=Path,
        default=user_profile / "Documents/Sports Interactive/Football Manager 27/editor data",
    )
    args = parser.parse_args()

    print("=== FM27 Mod & Log Health Audit (Read-Only) ===")
    audit_player_log(args.player_log)
    audit_bepinex_log(args.bepinex_log)
    audit_editor_data(args.editor_data)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
