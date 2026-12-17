"""Generate publication-quality vector SVG figures directly from results/results_export.json.

Zero external plotting dependencies required; deterministic and reproducible.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List, Tuple

METHODS = ["baseline", "full_profile", "selective_text", "steering", "hybrid"]
METHOD_LABELS = {
    "baseline": "Baseline",
    "full_profile": "Full Profile",
    "selective_text": "Selective Text",
    "steering": "Steering",
    "hybrid": "Hybrid",
}
COLORS = {
    "baseline": "#94a3b8",
    "full_profile": "#64748b",
    "selective_text": "#2563eb",
    "steering": "#ea580c",
    "hybrid": "#0d9488",
}


def _svg_header(width: int, height: int, title: str) -> List[str]:
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="{width}" height="{height}" font-family="Segoe UI, Arial, sans-serif">',
        f'  <rect width="{width}" height="{height}" fill="#ffffff"/>',
        f'  <text x="{width / 2:.1f}" y="28" text-anchor="middle" font-size="16" '
        f'font-weight="700" fill="#0f172a">{title}</text>',
    ]


def _draw_legend(lines: List[str], x_start: float, y: float) -> None:
    x = x_start
    for m in METHODS:
        lines.append(f'  <rect x="{x:.1f}" y="{y - 10:.1f}" width="12" height="12" rx="2" fill="{COLORS[m]}"/>')
        lines.append(
            f'  <text x="{x + 17:.1f}" y="{y:.1f}" font-size="11.5" fill="#334155">{METHOD_LABELS[m]}</text>'
        )
        x += 112


def _grouped_bar_chart(
    out_path: Path,
    title: str,
    subtitle: str,
    groups: List[Tuple[str, Dict[str, Tuple[float, float, float]]]],
    y_label: str = "Joint Success Rate",
) -> None:
    """Render a grouped bar chart with 95% CI error bars."""
    width, height = 780, 420
    left, right, top, bottom = 72, 24, 82, 68
    plot_w = width - left - right
    plot_h = height - top - bottom

    lines = _svg_header(width, height, title)
    lines.append(
        f'  <text x="{width / 2:.1f}" y="47" text-anchor="middle" font-size="11.5" fill="#64748b">{subtitle}</text>'
    )
    _draw_legend(lines, left + 55, 68)

    # Horizontal gridlines (0.0 to 1.0)
    for step in range(0, 6):
        val = step * 0.2
        y = top + plot_h * (1.0 - val)
        lines.append(
            f'  <line x1="{left}" y1="{y:.1f}" x2="{width - right}" y2="{y:.1f}" '
            f'stroke="#e2e8f0" stroke-width="1"/>'
        )
        lines.append(
            f'  <text x="{left - 10}" y="{y + 4:.1f}" text-anchor="end" font-size="11" fill="#475569">{int(val*100)}%</text>'
        )

    # Axes
    lines.append(f'  <line x1="{left}" y1="{top}" x2="{left}" y2="{top + plot_h}" stroke="#475569" stroke-width="1.2"/>')
    lines.append(f'  <line x1="{left}" y1="{top + plot_h}" x2="{width - right}" y2="{top + plot_h}" stroke="#475569" stroke-width="1.2"/>')
    lines.append(
        f'  <text x="20" y="{top + plot_h/2:.1f}" text-anchor="middle" font-size="12" font-weight="600" '
        f'fill="#334155" transform="rotate(-90 20 {top + plot_h/2:.1f})">{y_label}</text>'
    )

    n_groups = len(groups)
    group_slot = plot_w / n_groups
    bar_w = min(28.0, (group_slot * 0.78) / len(METHODS))
    group_bars_w = bar_w * len(METHODS)

    for g_idx, (g_label, values) in enumerate(groups):
        gx_center = left + group_slot * (g_idx + 0.5)
        start_x = gx_center - group_bars_w / 2.0

        for m_idx, m in enumerate(METHODS):
            rate, lo, hi = values[m]
            bx = start_x + m_idx * bar_w
            bh = plot_h * rate
            by = top + plot_h - bh
            lines.append(
                f'  <rect x="{bx + 1:.1f}" y="{by:.1f}" width="{bar_w - 2:.1f}" height="{bh:.1f}" '
                f'rx="2" fill="{COLORS[m]}"/>'
            )
            # 95% CI whisker
            y_lo = top + plot_h * (1.0 - max(0.0, lo))
            y_hi = top + plot_h * (1.0 - min(1.0, hi))
            cx = bx + bar_w / 2.0
            lines.append(f'  <line x1="{cx:.1f}" y1="{y_hi:.1f}" x2="{cx:.1f}" y2="{y_lo:.1f}" stroke="#0f172a" stroke-width="1.1"/>')
            lines.append(f'  <line x1="{cx - 3:.1f}" y1="{y_hi:.1f}" x2="{cx + 3:.1f}" y2="{y_hi:.1f}" stroke="#0f172a" stroke-width="1.1"/>')
            lines.append(f'  <line x1="{cx - 3:.1f}" y1="{y_lo:.1f}" x2="{cx + 3:.1f}" y2="{y_lo:.1f}" stroke="#0f172a" stroke-width="1.1"/>')
            lines.append(
                f'  <text x="{cx:.1f}" y="{min(y_hi - 5, by - 4):.1f}" text-anchor="middle" '
                f'font-size="9.5" font-weight="600" fill="#1e293b">{rate*100:.0f}%</text>'
            )

        lines.append(
            f'  <text x="{gx_center:.1f}" y="{top + plot_h + 22:.1f}" text-anchor="middle" '
            f'font-size="12" font-weight="600" fill="#0f172a">{g_label}</text>'
        )

    lines.append("</svg>")
    out_path.write_text("\n".join(lines), encoding="utf-8")


def _quality_vs_tokens_chart(out_path: Path, data: Dict[str, Any]) -> None:
    width, height = 760, 400
    left, right, top, bottom = 74, 34, 72, 58
    plot_w = width - left - right
    plot_h = height - top - bottom

    t1 = data["track1_single_summary"]["methods"]
    t2 = data["track2_e2e_summary"]["generation_summary"]["methods"]

    lines = _svg_header(width, height, "Quality vs. Input Prompt Cost (Qwen3-8B, bfloat16, L4 GPU)")
    lines.append(
        f'  <text x="{width / 2:.1f}" y="47" text-anchor="middle" font-size="11.5" fill="#64748b">'
        'Circles = Track 1 Single-Preference (n=120)   |   Squares = Track 2 End-to-End Multi-Session (n=90)</text>'
    )

    x_min, x_max = 45.0, 160.0
    for step in range(0, 6):
        val = step * 0.2
        y = top + plot_h * (1.0 - val)
        lines.append(f'  <line x1="{left}" y1="{y:.1f}" x2="{width - right}" y2="{y:.1f}" stroke="#e2e8f0" stroke-width="1"/>')
        lines.append(f'  <text x="{left - 10}" y="{y + 4:.1f}" text-anchor="end" font-size="11" fill="#475569">{int(val*100)}%</text>')

    for tok in (50, 75, 100, 125, 150):
        x = left + plot_w * ((tok - x_min) / (x_max - x_min))
        lines.append(f'  <line x1="{x:.1f}" y1="{top}" x2="{x:.1f}" y2="{top + plot_h}" stroke="#f1f5f9" stroke-width="1"/>')
        lines.append(f'  <text x="{x:.1f}" y="{top + plot_h + 18:.1f}" text-anchor="middle" font-size="11" fill="#475569">{tok}</text>')

    lines.append(f'  <line x1="{left}" y1="{top}" x2="{left}" y2="{top + plot_h}" stroke="#475569" stroke-width="1.2"/>')
    lines.append(f'  <line x1="{left}" y1="{top + plot_h}" x2="{width - right}" y2="{top + plot_h}" stroke="#475569" stroke-width="1.2"/>')
    lines.append(
        f'  <text x="{left + plot_w/2:.1f}" y="{height - 14}" text-anchor="middle" font-size="12" font-weight="600" fill="#334155">'
        'Mean Input Tokens per Request (Excluding One-Time / Extractor Overhead)</text>'
    )
    lines.append(
        f'  <text x="20" y="{top + plot_h/2:.1f}" text-anchor="middle" font-size="12" font-weight="600" '
        f'fill="#334155" transform="rotate(-90 20 {top + plot_h/2:.1f})">Joint Success Rate</text>'
    )

    for m in METHODS:
        # Track 1 circle
        x1 = left + plot_w * ((t1[m]["tokens"]["mean_input_tokens"] - x_min) / (x_max - x_min))
        y1 = top + plot_h * (1.0 - t1[m]["joint_success"]["rate"])
        lines.append(f'  <circle cx="{x1:.1f}" cy="{y1:.1f}" r="7" fill="{COLORS[m]}" stroke="#0f172a" stroke-width="1.2"/>')
        dy1 = -12 if m != "baseline" else 18
        lines.append(
            f'  <text x="{x1:.1f}" y="{y1 + dy1:.1f}" text-anchor="middle" font-size="10.5" font-weight="600" fill="#0f172a">'
            f'{METHOD_LABELS[m]} (T1)</text>'
        )

        # Track 2 square
        x2 = left + plot_w * ((t2[m]["tokens"]["mean_input_tokens"] - x_min) / (x_max - x_min))
        y2 = top + plot_h * (1.0 - t2[m]["joint_success"]["rate"])
        lines.append(
            f'  <rect x="{x2 - 6:.1f}" y="{y2 - 6:.1f}" width="12" height="12" fill="{COLORS[m]}" '
            f'stroke="#0f172a" stroke-width="1.2"/>'
        )
        dx2 = 0
        dy2 = -12
        if m == "full_profile":
            dx2, dy2 = 34, 14
        elif m == "selective_text":
            dx2, dy2 = -28, 16
        elif m == "hybrid":
            dx2, dy2 = 0, -13
        lines.append(
            f'  <text x="{x2 + dx2:.1f}" y="{y2 + dy2:.1f}" text-anchor="middle" font-size="10.5" font-weight="600" fill="#0f172a">'
            f'{METHOD_LABELS[m]} (T2)</text>'
        )

    lines.append("</svg>")
    out_path.write_text("\n".join(lines), encoding="utf-8")


def main() -> int:
    data = json.loads(Path("results/results_export.json").read_text(encoding="utf-8"))
    fig_dir = Path("results/figures")
    fig_dir.mkdir(parents=True, exist_ok=True)

    t1 = data["track1_single_summary"]["methods"]
    t1m = data["track1_multi_summary"]["methods"]
    t2 = data["track2_e2e_summary"]["generation_summary"]["methods"]

    # Fig 1: Overall comparison across the three main benchmarks
    _grouped_bar_chart(
        fig_dir / "fig1_overall_comparison.svg",
        "Overall Joint Success Across Experimental Tracks (Qwen3-8B)",
        "Error bars show 95% bootstrap confidence intervals",
        [
            (
                "Track 1: Single Pref (n=120)",
                {m: (t1[m]["joint_success"]["rate"], t1[m]["joint_success"]["ci_95_low"], t1[m]["joint_success"]["ci_95_high"]) for m in METHODS},
            ),
            (
                "Track 1: Multi-Pref (n=48)",
                {m: (t1m[m]["joint_success"]["rate"], t1m[m]["joint_success"]["ci_95_low"], t1m[m]["joint_success"]["ci_95_high"]) for m in METHODS},
            ),
            (
                "Track 2: E2E Multi-Session (n=90)",
                {m: (t2[m]["joint_success"]["rate"], t2[m]["joint_success"]["ci_95_low"], t2[m]["joint_success"]["ci_95_high"]) for m in METHODS},
            ),
        ],
    )

    # Fig 2: Track 1 Single per-preference breakdown
    _grouped_bar_chart(
        fig_dir / "fig2_per_preference.svg",
        "Track 1 Single-Preference Breakdown by Behavior Type (n=40 each)",
        "Stylistic preferences transfer via vectors; lexical acronym expansion requires text",
        [
            (
                "Concise (n=40)",
                {m: (t1[m]["by_preference"]["concise"]["joint_success"]["rate"], t1[m]["by_preference"]["concise"]["joint_success"]["ci_95_low"], t1[m]["by_preference"]["concise"]["joint_success"]["ci_95_high"]) for m in METHODS},
            ),
            (
                "Structured List (n=40)",
                {m: (t1[m]["by_preference"]["structured"]["joint_success"]["rate"], t1[m]["by_preference"]["structured"]["joint_success"]["ci_95_low"], t1[m]["by_preference"]["structured"]["joint_success"]["ci_95_high"]) for m in METHODS},
            ),
            (
                "Expand Acronyms (n=40)",
                {m: (t1[m]["by_preference"]["expand_acronyms"]["joint_success"]["rate"], t1[m]["by_preference"]["expand_acronyms"]["joint_success"]["ci_95_low"], t1[m]["by_preference"]["expand_acronyms"]["joint_success"]["ci_95_high"]) for m in METHODS},
            ),
        ],
    )

    # Fig 3: Seen vs Held-out OOD transfer
    _grouped_bar_chart(
        fig_dir / "fig3_ood_transfer.svg",
        "In-Distribution (Seen Families) vs. Held-Out OOD Transfer (Option Comparison)",
        "Track 1 Single-Preference: Seen (n=90) vs. Held-Out OOD (n=30)",
        [
            (
                "Seen Task Families (n=90)",
                {m: (t1[m]["transfer"]["seen_task_families"]["rate"], t1[m]["transfer"]["seen_task_families"]["ci_95_low"], t1[m]["transfer"]["seen_task_families"]["ci_95_high"]) for m in METHODS},
            ),
            (
                "Held-Out OOD: Option Comparison (n=30)",
                {m: (t1[m]["transfer"]["unseen_ood_task_family"]["rate"], t1[m]["transfer"]["unseen_ood_task_family"]["ci_95_low"], t1[m]["transfer"]["unseen_ood_task_family"]["ci_95_high"]) for m in METHODS},
            ),
        ],
    )

    # Fig 4: Quality vs Input Tokens
    _quality_vs_tokens_chart(fig_dir / "fig4_quality_vs_tokens.svg", data)

    print("Generated 4 SVG figures in:", fig_dir.resolve())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
