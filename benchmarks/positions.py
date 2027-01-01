"""[GÓI 5] Bộ 3 thế cờ mẫu (khai cuộc, trung cuộc, tàn cuộc) dùng chung cho benchmark."""

from __future__ import annotations

import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.core.constants import BLUE, EMPTY, RED
from src.core.rules import GameResult, check_terminal, generate_legal_moves
from src.core.state import GameState, new_game


def _count_pieces(state: GameState) -> int:
    return sum(1 for cell in state.board if cell != EMPTY)


def _pick_move_bias_capture(
    moves: list,
    rng: random.Random,
    prefer_capture_prob: float,
):
    captures = [m for m in moves if m.is_capture]
    if captures and rng.random() < prefer_capture_prob:
        return rng.choice(captures)
    return rng.choice(moves)


def _build_midgame(seed: int = 202701) -> GameState:
    """Sinh thế cờ trung cuộc hợp lệ: 10-14 nửa lượt, đã mở tâm ít nhất 1 phe."""
    for offset in range(500):
        rng = random.Random(seed + offset)
        state = new_game(version=1)
        target_plies = rng.choice((10, 12, 14))
        ok = True
        for _ in range(target_plies):
            moves = generate_legal_moves(state)
            if check_terminal(state, moves) != GameResult.ONGOING or not moves:
                ok = False
                break
            move = _pick_move_bias_capture(moves, rng, prefer_capture_prob=0.55)
            state.make_move(move)

        if not ok:
            continue
        if check_terminal(state) != GameResult.ONGOING:
            continue
        if state.captured[RED] >= 1 or state.captured[BLUE] >= 1:
            return state

    raise RuntimeError("Không sinh được thế cờ midgame hợp lệ.")


def _build_endgame(seed: int = 202799) -> GameState:
    """Sinh thế cờ tàn cuộc hợp lệ: còn 4-8 quân trên bàn và ván vẫn đang diễn ra."""
    for offset in range(2000):
        rng = random.Random(seed + offset)
        state = new_game(version=1)
        for _ in range(180):
            moves = generate_legal_moves(state)
            if check_terminal(state, moves) != GameResult.ONGOING or not moves:
                break
            move = _pick_move_bias_capture(moves, rng, prefer_capture_prob=0.92)
            state.make_move(move)
            n_pieces = _count_pieces(state)
            if 4 <= n_pieces <= 8 and check_terminal(state) == GameResult.ONGOING:
                # Tránh thế cờ bị kẹt 1 nước thắng ngay lập tức nếu có thể
                if len(generate_legal_moves(state)) >= 3:
                    return state

    raise RuntimeError("Không sinh được thế cờ endgame hợp lệ.")


def get_benchmark_positions() -> dict[str, GameState]:
    """Trả về dict tên thế cờ -> GameState cố định để đo công bằng."""
    return {
        "opening": new_game(version=1),
        "midgame": _build_midgame(),
        "endgame": _build_endgame(),
    }


if __name__ == "__main__":
    positions = get_benchmark_positions()
    for name, st in positions.items():
        print(
            f"{name:8s} | plies={len(st.history):2d} | pieces={_count_pieces(st):2d} "
            f"| cap(R/B)={st.captured[RED]}/{st.captured[BLUE]} "
            f"| legal={len(generate_legal_moves(st))}"
        )
