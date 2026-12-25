#!/usr/bin/env python3
"""FM27 Skin/UI Asset, Catalog CRC32 & FMF v8 / JSB Inspector (Read-Only).

Five non-destructive subcommands:
  - `skin`    : Validates plain USS skin folders (`skin.json`, `@import`, Unity UI Toolkit lint).
  - `catalog` : Scans `aa/catalog.bin` for bundle entries and reports embedded little-endian CRC32s.
  - `fmf`     : Verifies FM27 `.fmf` v8 header and decompresses frame 0 via Python 3.14 `compression.zstd`.
  - `fmf-toc` : Parses the full `.fmf` v8 recursive directory TOC (`toc_off + 18`, zstd).
  - `fmf-jsb` : Extracts and decodes an SI `.jsb` binary JSON entry inside `.fmf` v8 to stdout.
"""

from __future__ import annotations

import argparse
import json
import re
import struct
import sys
from pathlib import Path

UNSUPPORTED_USS_PATTERNS = [
    (re.compile(r"\bdisplay\s*:\s*grid\b", re.I), "CSS Grid (`display: grid`) is unsupported in Unity UI Toolkit; use Flexbox."),
    (re.compile(r"(?<!-unity-)\bfont-family\s*:", re.I), "Use `-unity-font-definition` instead of browser CSS `font-family`."),
    (re.compile(r"\b(?:box-shadow|text-shadow)\s*:", re.I), "CSS box/text-shadow is unsupported in standard Unity UI Toolkit USS."),
    (re.compile(r"::(?:before|after)\b", re.I), "Pseudo-elements `::before`/`::after` are unsupported in Unity UI Toolkit USS."),
]


def _require_zstd():
    try:
        from compression import zstd
        return zstd
    except ImportError as exc:
        raise RuntimeError("Python 3.14+ stdlib `compression.zstd` is required for .fmf decoding.") from exc


def parse_fmf_toc(fmf_path: Path) -> tuple[int, int, list[dict]]:
    zstd = _require_zstd()
    with fmf_path.open("rb") as f:
        hdr = f.read(26)
        if len(hdr) < 26 or hdr[:6] != b"\x02\x01fmf.":
            raise ValueError(f"Not a valid FM27 .fmf file (magic={hdr[:8]!r})")
        version = hdr[6]
        toc_off = struct.unpack_from("<Q", hdr, 9)[0]
        flag = hdr[25]
        # Empirical FM27 27.2.1 layout: zstd TOC frame begins at toc_off + 18.
        f.seek(toc_off + 18)
        toc = zstd.decompress(f.read())

    entries: list[dict] = []

    def read_str(pos: int) -> tuple[str, int]:
        ln = struct.unpack_from("<I", toc, pos)[0]
        return toc[pos + 4 : pos + 4 + ln].decode("utf-8", "replace"), pos + 4 + ln

    def parse_dir(pos: int, prefix: str = "") -> int:
        dname, pos = read_str(pos)
        cur = f"{prefix}/{dname}" if prefix else dname
        nfiles = struct.unpack_from("<I", toc, pos)[0]
        pos += 4
        for _ in range(nfiles):
            fname, pos = read_str(pos)
            ext, pos = read_str(pos)
            off, csz, usz, t1, t2 = struct.unpack_from("<QQQQQ", toc, pos)
            pos += 40
            entries.append({"path": f"{cur}/{fname}{ext}", "offset": off, "csz": csz, "usz": usz, "t1": t1, "t2": t2})
        ndirs = struct.unpack_from("<I", toc, pos)[0]
        pos += 4
        for _ in range(ndirs):
            pos = parse_dir(pos, cur)
        return pos

    end_pos = parse_dir(0)
    if end_pos != len(toc):
        raise ValueError(f"Incomplete TOC parse: {end_pos}/{len(toc)} bytes")
    return version, flag, entries


def decode_jsb(data: bytes):
    """Decode Sports Interactive `.jsb` nibble-tagged binary JSON."""
    pos = 0

    def read_key() -> str:
        nonlocal pos
        ln = data[pos]
        pos += 1
        key = data[pos : pos + ln].decode("utf-8", "replace")
        pos += ln
        return key

    def read_val():
        nonlocal pos
        tag = data[pos]
        pos += 1
        lo = tag & 0x0F
        hi = tag >> 4
        if lo == 0x0A:
            cnt = struct.unpack_from("<I", data, pos)[0] if hi == 0 else hi - 1
            if hi == 0:
                pos += 4
            return {read_key(): read_val() for _ in range(cnt)}
        if lo == 0x09:
            cnt = struct.unpack_from("<I", data, pos)[0] if hi == 0 else hi - 1
            if hi == 0:
                pos += 4
            return [read_val() for _ in range(cnt)]
        if lo == 0x08:
            ln = struct.unpack_from("<I", data, pos)[0] if hi == 0 else hi - 1
            if hi == 0:
                pos += 4
            s = data[pos : pos + ln].decode("utf-8", "replace")
            pos += ln
            return s
        if lo == 0x07:
            if hi == 0:
                val = struct.unpack_from("<d", data, pos)[0]
                pos += 8
                return val
            # Verified on FM27 27.2.1: hi=1 occurs 1,706x in qme_distribution_data.jsb
            # (601/601 10-bin vectors sum to 1.00000000); hi=2/3 verified in sum-to-1.0 weight vectors.
            if hi == 1:
                return 0.0
            if hi == 2:
                return 0.5
            if hi == 3:
                return 1.0
            return f"INLINE_F64(hi={hi})"
        if lo == 0x05:
            if hi == 0:
                val = struct.unpack_from("<Q", data, pos)[0]
                pos += 8
                return val
            return hi - 8
        if lo == 0x04:
            if hi == 0:
                val = struct.unpack_from("<I", data, pos)[0]
                pos += 4
                return val
            return hi - 8
        if lo == 0x02:
            if hi == 0:
                val = struct.unpack_from("<i", data, pos)[0]
                pos += 4
                return val
            return hi - 8
        if lo == 0x01:
            return bool(hi) if hi != 0 else True
        if lo == 0x00:
            return False if hi == 0 else None
        raise ValueError(f"Unknown JSB tag {tag:#x} at offset {pos - 1}")

    out = read_val()
    if pos != len(data):
        raise ValueError(f"Trailing JSB bytes: parsed {pos}/{len(data)}")
    return out


def cmd_skin(args: argparse.Namespace) -> int:
    skin_dir = args.path.resolve()
    if not skin_dir.exists():
        print(f"[ERROR] Skin directory not found: {skin_dir}", file=sys.stderr)
        return 2
    print(f"=== FM27 USS Skin Validation ({skin_dir}) ===")
    errors = 0
    warnings = 0

    meta_path = skin_dir / "skin.json"
    if not meta_path.exists():
        print("[ERROR] Missing skin.json")
        errors += 1
    else:
        try:
            meta = json.loads(meta_path.read_text(encoding="utf-8"))
            print(f"[OK] skin.json parsed | keys={sorted(meta.keys())}")
            for req in ("name", "version"):
                if req not in meta:
                    print(f"[WARN] skin.json missing recommended key '{req}'")
                    warnings += 1
            entry = meta.get("entry") or meta.get("stylesheet") or "main.uss"
            if not (skin_dir / entry).exists():
                print(f"[ERROR] Entry stylesheet missing: {entry}")
                errors += 1
        except json.JSONDecodeError as exc:
            print(f"[ERROR] Invalid skin.json: {exc}")
            errors += 1

    uss_files = sorted(skin_dir.rglob("*.uss"))
    print(f"USS files found: {len(uss_files)}")
    for uss in uss_files:
        text = uss.read_text(encoding="utf-8", errors="replace")
        for imp in re.findall(r'@import\s+(?:url\()?["\']([^"\']+)["\']\)?\s*;', text):
            target = (uss.parent / imp).resolve()
            if not target.exists():
                print(f"[ERROR] Missing @import target '{imp}' in {uss.name}")
                errors += 1
        for pat, msg in UNSUPPORTED_USS_PATTERNS:
            if pat.search(text):
                print(f"[WARN] {uss.name}: {msg}")
                warnings += 1
        if text.count("{") != text.count("}"):
            print(f"[ERROR] Unbalanced braces in {uss.name} ({text.count('{')} vs {text.count('}')})")
            errors += 1

    print(f"Summary: errors={errors}, warnings={warnings}")
    return 1 if errors > 0 else 0


def cmd_catalog(args: argparse.Namespace) -> int:
    cat_path = args.catalog.resolve()
    if not cat_path.exists():
        print(f"[ERROR] catalog.bin not found: {cat_path}", file=sys.stderr)
        return 2
    data = cat_path.read_bytes()
    bundle_dir = cat_path.parent / "StandaloneWindows64"
    needle = re.compile(rb"StandaloneWindows64\\([A-Za-z0-9_\-.\\]+\.bundle)")
    matches = []
    seen = set()
    for m in needle.finditer(data):
        bname = m.group(1).decode("ascii", "ignore")
        if bname in seen:
            continue
        seen.add(bname)
        if args.filter and args.filter.lower() not in bname.lower():
            continue
        tail = data[m.end() : m.end() + 56]
        md5_hex = ""
        crc_hex = ""
        if len(tail) >= 48 and tail[:4] == b" \x00\x00\x00":
            md5_hex = tail[4:36].decode("ascii", "ignore")
            crc_val = struct.unpack_from("<I", tail, 44)[0]
            crc_hex = f"{crc_val:08x}"
        disk = bundle_dir / bname
        exists = disk.exists()
        sz = disk.stat().st_size if exists else -1
        matches.append((bname, crc_hex, md5_hex, exists, sz))

    print(f"=== FM27 Addressables catalog.bin Inspection ({cat_path}) ===")
    print(f"Catalog size : {len(data):,} B")
    print(f"Bundles shown: {len(matches)} (filter={args.filter!r})")
    for bname, crc_hex, md5_hex, exists, sz in matches[: args.limit]:
        status = f"{sz:>10,} B" if exists else "MISSING   "
        print(f"  {bname:62s} | crc32={crc_hex or '????????'} | {status}")
    return 0


def cmd_fmf(args: argparse.Namespace) -> int:
    fmf_path = args.path.resolve()
    if not fmf_path.exists():
        print(f"[ERROR] .fmf file not found: {fmf_path}", file=sys.stderr)
        return 2
    with fmf_path.open("rb") as f:
        raw_hdr = f.read(64)
    sz = fmf_path.stat().st_size
    print(f"=== FM27 .fmf Inspection ({fmf_path.name}) ===")
    print(f"File size  : {sz:,} B")
    print(f"Magic hdr  : {raw_hdr[:8]!r}")
    is_fmf = raw_hdr[:6] == b"\x02\x01fmf."
    print(f"FMF valid  : {is_fmf} (version={raw_hdr[6] if len(raw_hdr) > 6 else -1})")
    z_off = raw_hdr.find(b"\x28\xb5\x2f\xfd")
    print(f"First zstd : offset {z_off}")
    if z_off != -1:
        try:
            zstd = _require_zstd()
        except RuntimeError as exc:
            print(f"[INFO] {exc}")
            return 0
        with fmf_path.open("rb") as f:
            f.seek(z_off)
            sample_in = f.read(4096)
        dc = zstd.ZstdDecompressor()
        out = dc.decompress(sample_in, max_length=2048)
        print(f"Frame0 out : {len(out)} B (sample={out[:120]!r})")
    return 0 if is_fmf else 1


def cmd_fmf_toc(args: argparse.Namespace) -> int:
    fmf_path = args.path.resolve()
    if not fmf_path.exists():
        print(f"[ERROR] .fmf file not found: {fmf_path}", file=sys.stderr)
        return 2
    version, flag, entries = parse_fmf_toc(fmf_path)
    filtered = [e for e in entries if not args.filter or args.filter.lower() in e["path"].lower()]
    print(f"=== FM27 .fmf v{version} TOC ({fmf_path.name}, flag={flag}) ===")
    print(f"Entries    : {len(filtered)} / {len(entries)} total (filter={args.filter!r})")
    for e in filtered[: args.limit]:
        print(f"  {e['path']:72s} | csz={e['csz']:>9,} | usz={e['usz']:>10,}")
    if len(filtered) > args.limit:
        print(f"  ... ({len(filtered) - args.limit} more entries)")
    return 0


def cmd_fmf_jsb(args: argparse.Namespace) -> int:
    fmf_path = args.path.resolve()
    if not fmf_path.exists():
        print(f"[ERROR] .fmf file not found: {fmf_path}", file=sys.stderr)
        return 2
    zstd = _require_zstd()
    _, _, entries = parse_fmf_toc(fmf_path)
    hits = [e for e in entries if e["path"].lower() == args.entry.lower() or e["path"].lower().endswith("/" + args.entry.lower())]
    if not hits:
        print(f"[ERROR] Entry not found in {fmf_path.name}: {args.entry}", file=sys.stderr)
        return 1
    meta = hits[0]
    with fmf_path.open("rb") as f:
        f.seek(26 + meta["offset"])
        raw = f.read(meta["csz"])
    payload = zstd.decompress(raw) if raw[:4] == b"\x28\xb5\x2f\xfd" else raw
    decoded = decode_jsb(payload)
    print(json.dumps(decoded, indent=2))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Read-only FM27 Skin/USS, catalog.bin & .fmf/.jsb inspector")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_skin = sub.add_parser("skin", help="Validate plain USS skin folder")
    p_skin.add_argument("path", type=Path)
    p_skin.set_defaults(func=cmd_skin)

    p_cat = sub.add_parser("catalog", help="List bundles and expected CRC32 from catalog.bin")
    p_cat.add_argument(
        "--catalog",
        type=Path,
        default=Path(r"<FM27_INSTALL_DIR>\fm_Data\StreamingAssets\aa\catalog.bin"),
    )
    p_cat.add_argument("--filter", type=str, default=None)
    p_cat.add_argument("--limit", type=int, default=20)
    p_cat.set_defaults(func=cmd_catalog)

    p_fmf = sub.add_parser("fmf", help="Inspect FM27 .fmf v8 header and first zstd frame")
    p_fmf.add_argument("path", type=Path)
    p_fmf.set_defaults(func=cmd_fmf)

    p_toc = sub.add_parser("fmf-toc", help="Parse full .fmf v8 recursive directory TOC")
    p_toc.add_argument("path", type=Path)
    p_toc.add_argument("--filter", type=str, default=None)
    p_toc.add_argument("--limit", type=int, default=30)
    p_toc.set_defaults(func=cmd_fmf_toc)

    p_jsb = sub.add_parser("fmf-jsb", help="Decode a .jsb binary JSON entry inside an .fmf v8 archive")
    p_jsb.add_argument("path", type=Path)
    p_jsb.add_argument("entry", type=str)
    p_jsb.set_defaults(func=cmd_fmf_jsb)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
