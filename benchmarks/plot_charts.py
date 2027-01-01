"""[GÓI 5] Đọc benchmarks/output/*.csv và vẽ biểu đồ matplotlib 300 DPI (.png)."""

from __future__ import annotations

import csv
import sys
from collections import defaultdict
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

OUTPUT_DIR = ROOT / "benchmarks" / "output"
SEARCH_CSV = OUTPUT_DIR / "search.csv"
ARENA_CSV = OUTPUT_DIR / "arena.csv"

ALGO_STYLE = {
    "Minimax": {"label": "Minimax thuần", "color": "#C62828", "marker": "o"},
    "AlphaBeta": {"label": "Alpha-Beta", "color": "#1565C0", "marker": "s"},
    "AlphaBetaOrdered": {
        "label": "Alpha-Beta + Move Ordering",
        "color": "#2E7D32",
        "marker": "^",
    },
}

POS_TITLES = {
    "opening": "Khai cuộc (opening)",
    "midgame": "Trung cuộc (midgame)",
    "endgame": "Tàn cuộc (endgame)",
}


def _load_search_csv(path: Path) -> dict[str, dict[str, list[tuple[int, int, float]]]]:
    data: dict[str, dict[str, list[tuple[int, int, float]]]] = defaultdict(
        lambda: defaultdict(list)
    )
    with path.open("r", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            pos = row["position"]
            algo = row["algo"]
            depth = int(row["depth"])
            nodes = int(row["nodes"])
            time_ms = float(row["time_ms"])
            data[pos][algo].append((depth, nodes, time_ms))
    for pos in data:
        for algo in data[pos]:
            data[pos][algo].sort(key=lambda t: t[0])
    return data


def _load_arena_csv(path: Path) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    with path.open("r", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            rows.append(
                {
                    "scenario": row["scenario"],
                    "match": row["match"],
                    "p1_wins": int(row["p1_wins"]),
                    "p2_wins": int(row["p2_wins"]),
                    "draws": int(row["draws"]),
                    "avg_plies": float(row["avg_plies"]),
                }
            )
    return rows


def plot_nodes_vs_depth(search_data: dict, out_path: Path) -> None:
    positions = [p for p in ("opening", "midgame", "endgame") if p in search_data]
    fig, axes = plt.subplots(1, len(positions), figsize=(5.2 * len(positions), 4.6), sharey=False)
    if len(positions) == 1:
        axes = [axes]

    for ax, pos in zip(axes, positions):
        for algo in ("Minimax", "AlphaBeta", "AlphaBetaOrdered"):
            pts = search_data[pos].get(algo)
            if not pts:
                continue
            ds = [t[0] for t in pts]
            ns = [max(t[1], 1) for t in pts]
            style = ALGO_STYLE[algo]
            ax.plot(
                ds,
                ns,
                marker=style["marker"],
                color=style["color"],
                linewidth=2.1,
                markersize=6.5,
                label=style["label"],
            )
        ax.set_yscale("log", base=10)
        ax.set_title(POS_TITLES.get(pos, pos), fontsize=11.5, fontweight="bold")
        ax.set_xlabel("Độ sâu tìm kiếm (D)", fontsize=10)
        ax.set_ylabel("Số nút duyệt (thang log10)", fontsize=10)
        ax.set_xticks([2, 3, 4, 5, 6])
        ax.grid(True, which="both", linestyle="--", alpha=0.45)

    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper center", bbox_to_anchor=(0.5, 0.99), ncol=3, frameon=True)
    fig.suptitle(
        "So sánh số nút duyệt theo độ sâu (Cờ Tướng Quân)",
        fontsize=13,
        fontweight="bold",
        y=1.06,
    )
    fig.tight_layout(rect=(0, 0, 1, 0.92))
    fig.savefig(out_path, dpi=300, bbox_inches="tight")
    plt.close(fig)


def plot_time_vs_depth(search_data: dict, out_path: Path) -> None:
    positions = [p for p in ("opening", "midgame", "endgame") if p in search_data]
    fig, axes = plt.subplots(1, len(positions), figsize=(5.2 * len(positions), 4.6), sharey=False)
    if len(positions) == 1:
        axes = [axes]

    for ax, pos in zip(axes, positions):
        for algo in ("Minimax", "AlphaBeta", "AlphaBetaOrdered"):
            pts = search_data[pos].get(algo)
            if not pts:
                continue
            ds = [t[0] for t in pts]
            ts = [max(t[2], 0.01) for t in pts]
            style = ALGO_STYLE[algo]
            ax.plot(
                ds,
                ts,
                marker=style["marker"],
                color=style["color"],
                linewidth=2.1,
                markersize=6.5,
                label=style["label"],
            )
        ax.axhline(
            1000.0,
            color="#D32F2F",
            linestyle="--",
            linewidth=1.6,
            label="Mốc 1000 ms (1 giây)",
        )
        ax.set_yscale("log", base=10)
        ax.set_title(POS_TITLES.get(pos, pos), fontsize=11.5, fontweight="bold")
        ax.set_xlabel("Độ sâu tìm kiếm (D)", fontsize=10)
        ax.set_ylabel("Thời gian phản hồi (ms, thang log10)", fontsize=10)
        ax.set_xticks([2, 3, 4, 5, 6])
        ax.grid(True, which="both", linestyle="--", alpha=0.45)

    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper center", bbox_to_anchor=(0.5, 0.99), ncol=4, frameon=True)
    fig.suptitle(
        "So sánh thời gian phản hồi theo độ sâu (mốc 1000 ms)",
        fontsize=13,
        fontweight="bold",
        y=1.06,
    )
    fig.tight_layout(rect=(0, 0, 1, 0.92))
    fig.savefig(out_path, dpi=300, bbox_inches="tight")
    plt.close(fig)


def plot_arena_winrate(arena_rows: list[dict[str, object]], out_path: Path) -> None:
    labels: list[str] = []
    p1_pcts: list[float] = []
    draw_pcts: list[float] = []
    p2_pcts: list[float] = []

    for r in arena_rows:
        total = int(r["p1_wins"]) + int(r["p2_wins"]) + int(r["draws"])
        if total == 0:
            continue
        match_name = str(r["match"])
        if r["scenario"] == "V1_AI_vs_AI":
            labels.append(f"Bản 1:\n{match_name}")
        else:
            short = match_name.replace(" (Red vs Blue)", "").replace("Slots ", "Cặp ")
            labels.append(f"Bản 2:\n{short}")
        p1_pcts.append(100.0 * int(r["p1_wins"]) / total)
        draw_pcts.append(100.0 * int(r["draws"]) / total)
        p2_pcts.append(100.0 * int(r["p2_wins"]) / total)

    x = np.arange(len(labels))
    width = 0.58

    fig, ax = plt.subplots(figsize=(9.5, 5.2))
    b1 = ax.bar(x, p1_pcts, width, label="P1 / Đỏ thắng (%)", color="#2E7D32")
    b2 = ax.bar(x, draw_pcts, width, bottom=p1_pcts, label="Hòa (%)", color="#F9A825")
    bottom_p2 = [a + b for a, b in zip(p1_pcts, draw_pcts)]
    b3 = ax.bar(x, p2_pcts, width, bottom=bottom_p2, label="P2 / Xanh thắng (%)", color="#C62828")

    for bars in (b1, b2, b3):
        for bar in bars:
            h = bar.get_height()
            if h >= 7.0:
                ax.text(
                    bar.get_x() + bar.get_width() / 2,
                    bar.get_y() + h / 2,
                    f"{h:.0f}%",
                    ha="center",
                    va="center",
                    color="white",
                    fontsize=9,
                    fontweight="bold",
                )

    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=9.5)
    ax.set_ylabel("Tỉ lệ (%)", fontsize=10.5)
    ax.set_ylim(0, 108)
    ax.set_title(
        "Tỉ lệ thắng / hòa / thua giữa các mức AI (Bản 1) và 3 cặp đặt 2 Tướng (Bản 2)",
        fontsize=12.5,
        fontweight="bold",
        pad=12,
    )
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.14), ncol=3, frameon=True)
    ax.grid(axis="y", linestyle="--", alpha=0.4)

    fig.tight_layout()
    fig.savefig(out_path, dpi=300, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    search_data = _load_search_csv(SEARCH_CSV)
    arena_rows = _load_arena_csv(ARENA_CSV)

    p1 = OUTPUT_DIR / "nodes_vs_depth.png"
    p2 = OUTPUT_DIR / "time_vs_depth.png"
    p3 = OUTPUT_DIR / "arena_winrate.png"

    plot_nodes_vs_depth(search_data, p1)
    plot_time_vs_depth(search_data, p2)
    plot_arena_winrate(arena_rows, p3)

    print("Đã xuất 3 biểu đồ 300 DPI:")
    print(" -", p1)
    print(" -", p2)
    print(" -", p3)


if __name__ == "__main__":
    main()
