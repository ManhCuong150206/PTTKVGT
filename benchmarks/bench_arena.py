"""[GÓI 5] Cho các mức AI tự đấu (40 ván/cặp, đổi phe) + thử 3 cặp đặt 2 Tướng Bản 2 -> output/arena.csv."""

from __future__ import annotations

import csv
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.ai.alphabeta import AlphaBetaAI, AlphaBetaOrderedAI
from src.ai.greedy import GreedyAI
from src.core.constants import BLUE, RED
from src.core.rules import GameResult, check_terminal
from src.core.state import new_game

OUTPUT_CSV = ROOT / "benchmarks" / "output" / "arena.csv"
MAX_PLIES = 160


def _play_single_game(
    red_ai,
    blue_ai,
    version: int = 1,
    red_general_slots: tuple[int, int] | None = None,
) -> tuple[GameResult, int]:
    state = new_game(version=version, red_general_slots=red_general_slots)
    plies = 0
    while plies < MAX_PLIES:
        status = check_terminal(state)
        if status != GameResult.ONGOING:
            return status, plies
        ai = red_ai if state.turn == RED else blue_ai
        move, _ = ai.choose_move(state)
        if move is None:
            return (GameResult.BLUE_WIN if state.turn == RED else GameResult.RED_WIN), plies
        state.make_move(move)
        plies += 1
    return GameResult.DRAW, plies


def _run_matchup(
    scenario: str,
    match_name: str,
    p1_factory,
    p2_factory,
    n_games: int,
    version: int = 1,
    red_general_slots: tuple[int, int] | None = None,
    swap_sides: bool = True,
) -> dict[str, object]:
    p1_wins = 0
    p2_wins = 0
    draws = 0
    total_plies = 0

    for game_idx in range(n_games):
        random.seed(1000 + game_idx)
        p1_is_red = True if not swap_sides else (game_idx < n_games // 2)
        p1_ai = p1_factory()
        p2_ai = p2_factory()
        if p1_is_red:
            res, plies = _play_single_game(p1_ai, p2_ai, version, red_general_slots)
            if res == GameResult.RED_WIN:
                p1_wins += 1
            elif res == GameResult.BLUE_WIN:
                p2_wins += 1
            else:
                draws += 1
        else:
            res, plies = _play_single_game(p2_ai, p1_ai, version, red_general_slots)
            if res == GameResult.BLUE_WIN:
                p1_wins += 1
            elif res == GameResult.RED_WIN:
                p2_wins += 1
            else:
                draws += 1
        total_plies += plies

    avg_plies = round(total_plies / n_games, 2) if n_games > 0 else 0.0
    print(
        f"  [{scenario}] {match_name:24s} | p1={p1_wins:2d} p2={p2_wins:2d} "
        f"draw={draws:2d} | avg_plies={avg_plies:.1f}"
    )
    return {
        "scenario": scenario,
        "match": match_name,
        "p1_wins": p1_wins,
        "p2_wins": p2_wins,
        "draws": draws,
        "avg_plies": avg_plies,
    }


def main() -> None:
    OUTPUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    rows: list[dict[str, object]] = []

    print("=== Đấu trường Bản 1 (40 ván/cặp, đổi phe 20-20) ===")
    rows.append(
        _run_matchup(
            scenario="V1_AI_vs_AI",
            match_name="Hard vs Medium",
            p1_factory=lambda: AlphaBetaOrderedAI(max_depth=5, time_limit_ms=350.0),
            p2_factory=lambda: AlphaBetaAI(depth=3),
            n_games=40,
            version=1,
            swap_sides=True,
        )
    )
    rows.append(
        _run_matchup(
            scenario="V1_AI_vs_AI",
            match_name="Hard vs Easy",
            p1_factory=lambda: AlphaBetaOrderedAI(max_depth=5, time_limit_ms=350.0),
            p2_factory=GreedyAI,
            n_games=40,
            version=1,
            swap_sides=True,
        )
    )

    print("\n=== Đấu trường Bản 2 (3 cặp đặt 2 Tướng Đỏ x 30 ván) ===")
    for slots in ((2, 6), (2, 8), (6, 8)):
        rows.append(
            _run_matchup(
                scenario="V2_General_Slots",
                match_name=f"Slots {slots[0]},{slots[1]} (Red vs Blue)",
                p1_factory=lambda: AlphaBetaOrderedAI(max_depth=5, time_limit_ms=300.0),
                p2_factory=lambda: AlphaBetaOrderedAI(max_depth=5, time_limit_ms=300.0),
                n_games=30,
                version=2,
                red_general_slots=slots,
                swap_sides=False,  # p1 luôn là Đỏ (2 Tướng) để đo lợi thế cặp ô đặt Tướng
            )
        )

    fieldnames = ["scenario", "match", "p1_wins", "p2_wins", "draws", "avg_plies"]
    with OUTPUT_CSV.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"\nĐã xuất {len(rows)} dòng vào: {OUTPUT_CSV}")


if __name__ == "__main__":
    main()
