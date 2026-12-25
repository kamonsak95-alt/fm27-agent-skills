#!/usr/bin/env python3
"""FM27 Graphics Pack config.xml Validator (Read-Only).

Validates XML syntax, preload="false" memory hygiene, missing referenced image
files, and duplicate `to="..."` resource mappings across an FM27 graphics tree.
"""

from __future__ import annotations

import argparse
import sys
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path

IMAGE_EXTS = (".png", ".dds", ".jpg", ".jpeg", ".tga")


def validate_graphics_dir(root: Path, check_images: bool = True) -> int:
    config_files = sorted(root.rglob("config.xml"))
    if not config_files:
        print(f"[INFO] No config.xml files found under: {root}")
        return 0

    xml_errors = 0
    preload_warnings = 0
    missing_images = 0
    total_mappings = 0
    to_registry: dict[str, list[Path]] = defaultdict(list)

    for cfg in config_files:
        try:
            tree = ET.parse(cfg)
            el_root = tree.getroot()
        except ET.ParseError as exc:
            print(f"[ERROR] Malformed XML: {cfg} -> {exc}")
            xml_errors += 1
            continue

        # Check preload="false" hygiene
        preload_ok = False
        for b in el_root.findall("boolean"):
            if b.attrib.get("id") == "preload" and b.attrib.get("value", "").lower() == "false":
                preload_ok = True
                break
        if not preload_ok:
            print(f"[WARN] Missing preload=\"false\" (RAM risk): {cfg}")
            preload_warnings += 1

        # Build fast lookup of image stems in the same directory
        existing_stems: set[str] = set()
        if check_images:
            for item in cfg.parent.iterdir():
                if item.is_file() and item.suffix.lower() in IMAGE_EXTS:
                    existing_stems.add(item.stem.lower())

        for rec in el_root.findall(".//list[@id='maps']/record"):
            src = rec.attrib.get("from", "").strip()
            dst = rec.attrib.get("to", "").strip()
            if not src or not dst:
                continue
            total_mappings += 1
            to_registry[dst.lower()].append(cfg)
            if check_images and src.lower() not in existing_stems:
                # Only report first 10 missing per file to keep output concise
                if missing_images < 10:
                    print(f"[WARN] Missing image for from=\"{src}\" in {cfg}")
                missing_images += 1

    duplicates = {k: v for k, v in to_registry.items() if len(v) > 1}

    print("\n=== FM27 Graphics Validation Summary ===")
    print(f"Root scanned       : {root}")
    print(f"config.xml files   : {len(config_files)}")
    print(f"Total mappings     : {total_mappings}")
    print(f"XML parse errors   : {xml_errors}")
    print(f"Preload warnings   : {preload_warnings}")
    print(f"Missing images     : {missing_images}")
    print(f"Duplicate mappings : {len(duplicates)}")

    if duplicates:
        print("\nSample duplicate `to` mappings (first 5):")
        for target, paths in list(duplicates.items())[:5]:
            print(f"  - {target} ({len(paths)} packs): {paths[0].parent.name} vs {paths[1].parent.name}")

    return 1 if xml_errors > 0 else 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate FM27 graphics config.xml packs.")
    parser.add_argument("path", type=Path, help="Path to graphics directory or single pack folder")
    parser.add_argument("--no-image-check", action="store_true", help="Skip checking referenced image files")
    args = parser.parse_args()
    if not args.path.exists():
        print(f"[ERROR] Path does not exist: {args.path}", file=sys.stderr)
        return 2
    return validate_graphics_dir(args.path, check_images=not args.no_image_check)


if __name__ == "__main__":
    raise SystemExit(main())
