"""
B1 plots PL-1 and PL-2 from b1_rtt_stats_*.json (no pcapng / log edits).
Uses T2/T3 as measured by netlab_gen.py (handout table text says T1/T3).
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

ANALYSIS = Path(__file__).resolve().parent
WINDOWS = ["D1_W1", "D1_W2", "D1_W3", "D2_W1", "D2_W2", "D2_W3"]
XLABELS = ["D1W1", "D1W2", "D1W3", "D2W1", "D2W2", "D2W3"]
BANDS = ["W1", "W2", "W3"]
ROLLS = ["2024CS10499", "2024CS10411"]
COLORS = {"2024CS10499": "#1f4e79", "2024CS10411": "#c45c26"}
SHORT = {"2024CS10499": "10499", "2024CS10411": "10411"}


def load(roll: str) -> dict:
    return json.loads((ANALYSIS / f"b1_rtt_stats_{roll}.json").read_text(encoding="utf-8"))


def series(data: dict, target: str, field: str) -> list[float]:
    by_w = {
        r["window"]: r[field]
        for r in data["rows"]
        if r["target"] == target
    }
    return [by_w[w] for w in WINDOWS]


def plot_pl1(data_by_roll: dict[str, dict]) -> Path:
    fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.6), sharey=False)
    targets = [("T2", "T2 · www.iitd.ac.in"), ("T3", "T3 · 8.8.8.8")]
    x = np.arange(len(WINDOWS))

    for ax, (tag, title) in zip(axes, targets):
        for roll in ROLLS:
            d = data_by_roll[roll]
            med = series(d, tag, "median_ms")
            p95 = series(d, tag, "p95_linear_ms")
            c = COLORS[roll]
            ax.plot(
                x, med, color=c, marker="o", linewidth=2, markersize=5,
                label=f"{SHORT[roll]} median",
            )
            ax.plot(
                x, p95, color=c, marker="s", linewidth=2, markersize=5,
                linestyle="--", label=f"{SHORT[roll]} p95",
            )
        ax.set_title(title, fontsize=11)
        ax.set_xticks(x)
        ax.set_xticklabels(XLABELS)
        ax.set_xlabel("Capture window")
        ax.set_ylabel("RTT (ms)")
        ax.grid(True, alpha=0.35)
        ax.legend(fontsize=8, loc="upper left")

    fig.suptitle(
        "PL-1 · RTT median and p95 by window (both teammates)",
        fontsize=12,
        fontweight="bold",
        y=1.02,
    )
    fig.tight_layout()
    out = ANALYSIS / "PL1_rtt_median_p95.png"
    fig.savefig(out, dpi=160, bbox_inches="tight")
    fig.savefig(ANALYSIS / "PL1_rtt_median_p95.pdf", bbox_inches="tight")
    plt.close(fig)
    return out


def plot_pl2(data_by_roll: dict[str, dict]) -> Path:
    """Grouped bars: per band, p95 of pooled D1+D2 ping RTTs (T2/T3 separate)."""
    fig, axes = plt.subplots(1, 2, figsize=(10.5, 4.6), sharey=False)
    targets = [("T2", "T2 · www.iitd.ac.in"), ("T3", "T3 · 8.8.8.8")]
    x = np.arange(len(BANDS))
    width = 0.35

    for ax, (tag, title) in zip(axes, targets):
        for i, roll in enumerate(ROLLS):
            vals = [
                data_by_roll[roll]["pl2_band_p95"][b][tag]["pooled_p95_linear_ms"]
                for b in BANDS
            ]
            offset = (i - 0.5) * width
            bars = ax.bar(
                x + offset,
                vals,
                width,
                label=SHORT[roll],
                color=COLORS[roll],
                edgecolor="black",
                linewidth=0.4,
            )
            for bar, v in zip(bars, vals):
                ax.text(
                    bar.get_x() + bar.get_width() / 2,
                    bar.get_height(),
                    f"{v:.1f}",
                    ha="center",
                    va="bottom",
                    fontsize=7,
                )
        ax.set_title(title, fontsize=11)
        ax.set_xticks(x)
        ax.set_xticklabels(["W1 (morning)", "W2 (afternoon)", "W3 (evening)"])
        ax.set_xlabel("Window band (D1+D2 samples pooled, then p95)")
        ax.set_ylabel("RTT p95 (ms)")
        ax.grid(True, axis="y", alpha=0.35)
        ax.legend(fontsize=9)

    fig.suptitle(
        "PL-2 · RTT p95 by band (T2/T3 pooled across D1+D2, then p95)",
        fontsize=12,
        fontweight="bold",
        y=1.02,
    )
    fig.tight_layout()
    out = ANALYSIS / "PL2_rtt_p95_by_band.png"
    fig.savefig(out, dpi=160, bbox_inches="tight")
    fig.savefig(ANALYSIS / "PL2_rtt_p95_by_band.pdf", bbox_inches="tight")
    plt.close(fig)
    return out


def main() -> None:
    data_by_roll = {roll: load(roll) for roll in ROLLS}
    p1 = plot_pl1(data_by_roll)
    p2 = plot_pl2(data_by_roll)
    print(f"wrote {p1}")
    print(f"wrote {ANALYSIS / 'PL1_rtt_median_p95.pdf'}")
    print(f"wrote {p2}")
    print(f"wrote {ANALYSIS / 'PL2_rtt_p95_by_band.pdf'}")


if __name__ == "__main__":
    main()
