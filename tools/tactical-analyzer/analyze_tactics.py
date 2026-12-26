#!/usr/bin/env python3
"""FM27 Controlled Tactical Experiment Analyzer (Phase 9).

Compares Control vs Variant match CSV logs across points, xG/90, xGA/90,
xGD/90, shot quality (xG/Shot), and late-game concession (mins 70-90).
"""

from __future__ import annotations

import argparse
import csv
import math
from dataclasses import dataclass
from pathlib import Path


@dataclass
class TacticSummary:
    label: str
    matches: int
    pts_per_game: float
    gf_per_game: float
    ga_per_game: float
    xg_per_game: float
    xga_per_game: float
    xgd_per_game: float
    xg_per_shot_for: float | None
    xg_per_shot_against: float | None
    late_ga_per_game: float | None
    xg_per90: float
    xga_per90: float
    xgd_per90: float
    box_per90: float | None
    assumed_minutes: bool


def load_summary(csv_path: Path, label: str) -> TacticSummary:
    with csv_path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        fields = reader.fieldnames or []
        required = {"gf", "ga", "xg_for", "xg_against", "shots_for", "shots_against"}
        if not required.issubset(fields) or len(fields) != len(set(fields)):
            raise ValueError(f"Missing or duplicate CSV columns in {csv_path}: {required - set(fields)}")
        rows = list(reader)
    n = len(rows)
    if n == 0:
        raise ValueError(f"No match rows in {csv_path}")

    minutes = 0
    late, box = [], []
    for line, row in enumerate(rows, 2):
        try:
            if None in row:
                raise ValueError("extra columns")
            for key in required:
                value = float(row[key]) if key.startswith("xg_") else int(row[key])
                if not math.isfinite(value) or value < 0:
                    raise ValueError(key)
            duration = int(row.get("minutes", 90))
            if duration <= 0:
                raise ValueError("minutes")
            minutes += duration
            for key, limit, values in (("ga_70_90", "ga", late),
                                       ("shots_faced_inside_box", "shots_against", box)):
                if row.get(key) not in (None, ""):
                    count = int(row[key])
                    if not 0 <= count <= int(row[limit]):
                        raise ValueError(key)
                    values.append(count)
        except (ValueError, TypeError) as exc:
            raise ValueError(f"{csv_path} row {line}: {exc}") from exc
    pts = sum(3 if int(r["gf"]) > int(r["ga"]) else (1 if int(r["gf"]) == int(r["ga"]) else 0) for r in rows)
    gf = sum(int(r["gf"]) for r in rows)
    ga = sum(int(r["ga"]) for r in rows)
    xg = sum(float(r["xg_for"]) for r in rows)
    xga = sum(float(r["xg_against"]) for r in rows)
    shots_f = sum(int(r["shots_for"]) for r in rows)
    shots_a = sum(int(r["shots_against"]) for r in rows)

    return TacticSummary(
        label=label,
        matches=n,
        pts_per_game=pts / n,
        gf_per_game=gf / n,
        ga_per_game=ga / n,
        xg_per_game=xg / n,
        xga_per_game=xga / n,
        xgd_per_game=(xg - xga) / n,
        xg_per_shot_for=xg / shots_f if shots_f else None,
        xg_per_shot_against=xga / shots_a if shots_a else None,
        late_ga_per_game=sum(late) / n if len(late) == n else None,
        xg_per90=xg * 90 / minutes,
        xga_per90=xga * 90 / minutes,
        xgd_per90=(xg - xga) * 90 / minutes,
        box_per90=sum(box) * 90 / minutes if len(box) == n else None,
        assumed_minutes="minutes" not in fields,
    )


def print_comparison(ctrl: TacticSummary, var: TacticSummary) -> None:
    print(f"\n=== FM27 Tactical Experiment Comparison ===")
    print(f"Control: {ctrl.label} (n={ctrl.matches}) vs Variant: {var.label} (n={var.matches})\n")
    metrics = [
        ("Points / Match", ctrl.pts_per_game, var.pts_per_game),
        ("GF / Match", ctrl.gf_per_game, var.gf_per_game),
        ("GA / Match", ctrl.ga_per_game, var.ga_per_game),
        ("xG For / 90", ctrl.xg_per90, var.xg_per90),
        ("xG Against / 90", ctrl.xga_per90, var.xga_per90),
        ("xGD / 90", ctrl.xgd_per90, var.xgd_per90),
        ("Box shots faced /90", ctrl.box_per90, var.box_per90),
        ("xG / Shot For", ctrl.xg_per_shot_for, var.xg_per_shot_for),
        ("xG / Shot Against", ctrl.xg_per_shot_against, var.xg_per_shot_against),
        ("Late GA (70-90')", ctrl.late_ga_per_game, var.late_ga_per_game),
    ]
    print(f"{'Metric':<20} | {'Control':>8} | {'Variant':>8} | {'Delta':>8}")
    print("-" * 54)
    for name, c_val, v_val in metrics:
        if c_val is None or v_val is None:
            left = "UNKNOWN" if c_val is None else f"{c_val:.3f}"
            right = "UNKNOWN" if v_val is None else f"{v_val:.3f}"
            print(f"{name:<20} | {left:>8} | {right:>8} |  UNKNOWN")
            continue
        print(f"{name:<20} | {c_val:>8.3f} | {v_val:>8.3f} | {v_val - c_val:>+8.3f}")

    for group in (ctrl, var):
        if group.assumed_minutes:
            print(f"[NOTE] {group.label}: no minutes column, assuming 90 minutes per match.")
    if min(ctrl.matches, var.matches) < 20:
        print("\n[NOTE] Sample size < 20 matches: treat as directional EXPERIMENTAL signal, not conclusive.")


def main() -> int:
    parser = argparse.ArgumentParser(description="Compare Control vs Variant FM27 tactical CSV logs.")
    parser.add_argument("--control", type=Path, required=True)
    parser.add_argument("--variant", type=Path, required=True)
    args = parser.parse_args()
    ctrl = load_summary(args.control, args.control.stem)
    var = load_summary(args.variant, args.variant.stem)
    print_comparison(ctrl, var)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
