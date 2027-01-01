"""[GÓI 5] Đo số nút, số lần cắt tỉa, thời gian (ms) giữa Minimax / AlphaBeta / Ordered -> output/search.csv."""

from __future__ import annotations

import csv
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from benchmarks.positions import get_benchmark_positions
from src.ai.alphabeta import AlphaBetaAI, AlphaBetaOrderedAI
from src.ai.minimax import MinimaxAI

OUTPUT_CSV = ROOT / "benchmarks" / "output" / "search.csv"
MINIMAX_SKIP_THRESHOLD_MS = 15_000.0  # Dừng tăng độ sâu Minimax nếu vượt quá 15s ở độ sâu trước


def _run_benchmark_row(
    pos_name: str,
    algo_name: str,
    depth: int,
    ai,
    state,
) -> dict[str, object]:
    work_state = state.clone()
    move, stats = ai.choose_move(work_state)
    _ = move
    return {
        "position": pos_name,
        "algo": algo_name,
        "depth": depth,
        "nodes": stats.nodes,
        "cutoffs": stats.cutoffs,
        "time_ms": round(stats.time_ms, 3),
        "score": round(stats.score, 3),
    }


def main() -> None:
    OUTPUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    positions = get_benchmark_positions()
    rows: list[dict[str, object]] = []
    warnings: list[str] = []

    for pos_name, state in positions.items():
        print(f"\n=== Thế cờ: {pos_name} ===")
        minimax_stopped = False

        for depth in (2, 3, 4, 5, 6):
            scores_at_depth: dict[str, float] = {}

            # 1. Minimax thuần (D = 2..5, dừng sớm nếu quá chậm)
            if depth <= 5 and not minimax_stopped:
                row = _run_benchmark_row(
                    pos_name,
                    "Minimax",
                    depth,
                    MinimaxAI(depth=depth),
                    state,
                )
                rows.append(row)
                scores_at_depth["Minimax"] = float(row["score"])
                print(
                    f"  Minimax          D={depth} | nodes={row['nodes']:>9,} "
                    f"| cutoffs={row['cutoffs']:>6,} | time={row['time_ms']:>9.2f} ms | score={row['score']}"
                )
                if float(row["time_ms"]) >= MINIMAX_SKIP_THRESHOLD_MS:
                    minimax_stopped = True
                    print(f"  -> Dừng Minimax ở D={depth} trên '{pos_name}' do quá chậm.")

            # 2. Alpha-Beta cơ bản (D = 2..5)
            if depth <= 5:
                row = _run_benchmark_row(
                    pos_name,
                    "AlphaBeta",
                    depth,
                    AlphaBetaAI(depth=depth),
                    state,
                )
                rows.append(row)
                scores_at_depth["AlphaBeta"] = float(row["score"])
                print(
                    f"  AlphaBeta        D={depth} | nodes={row['nodes']:>9,} "
                    f"| cutoffs={row['cutoffs']:>6,} | time={row['time_ms']:>9.2f} ms | score={row['score']}"
                )

            # 3. Alpha-Beta + Move Ordering (D = 2..6, không giới hạn thời gian)
            row = _run_benchmark_row(
                pos_name,
                "AlphaBetaOrdered",
                depth,
                AlphaBetaOrderedAI(max_depth=depth, time_limit_ms=None),
                state,
            )
            rows.append(row)
            scores_at_depth["AlphaBetaOrdered"] = float(row["score"])
            print(
                f"  AlphaBetaOrdered D={depth} | nodes={row['nodes']:>9,} "
                f"| cutoffs={row['cutoffs']:>6,} | time={row['time_ms']:>9.2f} ms | score={row['score']}"
            )

            # Kiểm tra khớp điểm giữa các thuật toán cùng độ sâu
            score_vals = list(scores_at_depth.values())
            if len(score_vals) >= 2 and not all(
                math.isclose(v, score_vals[0], abs_tol=1e-6) for v in score_vals[1:]
            ):
                msg = (
                    f"[CẢNH BÁO] Lệch score ở ({pos_name}, D={depth}): {scores_at_depth}"
                )
                print("  " + msg)
                warnings.append(msg)

    fieldnames = ["position", "algo", "depth", "nodes", "cutoffs", "time_ms", "score"]
    with OUTPUT_CSV.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"\nĐã xuất {len(rows)} dòng vào: {OUTPUT_CSV}")
    if warnings:
        print(f"Có {len(warnings)} cảnh báo lệch điểm.")
    else:
        print("Kiểm tra nhất quán điểm số: KHỚP 100% giữa các thuật toán.")


if __name__ == "__main__":
    main()
