#!/usr/bin/env python3
"""FM27 Controlled Tactical Experiment Analyzer (Phase 9).

Compares Control vs Variant match CSV logs across points, xG/90, xGA/90,
xGD/90, shot quality (xG/Shot), and late-game concession (mins 70-90).
"""

from __future__ import annotations

import argparse
import csv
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
    xg_per_shot_for: float
    xg_per_shot_against: float
    late_ga_per_game: float


def load_summary(csv_path: Path, label: str) -> TacticSummary:
    rows = list(csv.DictReader(csv_path.open(encoding="utf-8")))
    n = len(rows)
    if n == 0:
        raise ValueError(f"No match rows in {csv_path}")

    pts = sum(3 if int(r["gf"]) > int(r["ga"]) else (1 if int(r["gf"]) == int(r["ga"]) else 0) for r in rows)
    gf = sum(int(r["gf"]) for r in rows)
    ga = sum(int(r["ga"]) for r in rows)
    xg = sum(float(r["xg_for"]) for r in rows)
    xga = sum(float(r["xg_against"]) for r in rows)
    shots_f = sum(int(r["shots_for"]) for r in rows)
    shots_a = sum(int(r["shots_against"]) for r in rows)
    late_ga = sum(int(r.get("ga_70_90", 0)) for r in rows)

    return TacticSummary(
        label=label,
        matches=n,
        pts_per_game=pts / n,
        gf_per_game=gf / n,
        ga_per_game=ga / n,
        xg_per_game=xg / n,
        xga_per_game=xga / n,
        xgd_per_game=(xg - xga) / n,
        xg_per_shot_for=xg / shots_f if shots_f else 0.0,
        xg_per_shot_against=xga / shots_a if shots_a else 0.0,
        late_ga_per_game=late_ga / n,
    )


def print_comparison(ctrl: TacticSummary, var: TacticSummary) -> None:
    print(f"\n=== FM27 Tactical Experiment Comparison ===")
    print(f"Control: {ctrl.label} (n={ctrl.matches}) vs Variant: {var.label} (n={var.matches})\n")
    metrics = [
        ("Points / Match", ctrl.pts_per_game, var.pts_per_game),
        ("GF / Match", ctrl.gf_per_game, var.gf_per_game),
        ("GA / Match", ctrl.ga_per_game, var.ga_per_game),
        ("xG For / 90", ctrl.xg_per_game, var.xg_per_game),
        ("xG Against / 90", ctrl.xga_per_game, var.xga_per_game),
        ("xGD / 90", ctrl.xgd_per_game, var.xgd_per_game),
        ("xG / Shot For", ctrl.xg_per_shot_for, var.xg_per_shot_for),
        ("xG / Shot Against", ctrl.xg_per_shot_against, var.xg_per_shot_against),
        ("Late GA (70-90')", ctrl.late_ga_per_game, var.late_ga_per_game),
    ]
    print(f"{'Metric':<20} | {'Control':>8} | {'Variant':>8} | {'Delta':>8}")
    print("-" * 54)
    for name, c_val, v_val in metrics:
        print(f"{name:<20} | {c_val:>8.3f} | {v_val:>8.3f} | {v_val - c_val:>+8.3f}")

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
