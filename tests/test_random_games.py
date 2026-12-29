"""[GÓI 1] Fuzz test: 100 ván ngẫu nhiên (seed cố định) không crash, luôn kết thúc."""

from __future__ import annotations

import random

from src.core.constants import V2_GENERAL_SLOTS
from src.core.rules import (
    GameResult,
    check_terminal,
    count_mobility,
    generate_legal_moves,
)
from src.core.state import compute_zobrist, new_game


def test_100_random_games() -> None:
    rng = random.Random(42)
    v2_slot_pairs = (
        (V2_GENERAL_SLOTS[0], V2_GENERAL_SLOTS[1]),
        (V2_GENERAL_SLOTS[0], V2_GENERAL_SLOTS[2]),
        (V2_GENERAL_SLOTS[1], V2_GENERAL_SLOTS[2]),
    )

    for game_idx in range(100):
        if game_idx % 2 == 0:
            state = new_game(version=1)
        else:
            state = new_game(version=2, red_general_slots=v2_slot_pairs[game_idx % 3])

        records = []
        while True:
            legal_moves = generate_legal_moves(state)
            assert count_mobility(state, state.turn) == len(legal_moves)
            result = check_terminal(state, legal_moves)
            if result != GameResult.ONGOING:
                assert result in (
                    GameResult.RED_WIN,
                    GameResult.BLUE_WIN,
                    GameResult.DRAW,
                )
                break

            assert len(legal_moves) > 0
            move = rng.choice(legal_moves)
            records.append(state.make_move(move))
            assert state.zobrist == compute_zobrist(
                state.board, state.turn, state.captured
            )

        # Kiểm tra hoàn tác toàn bộ ván đầu tiên của mỗi bản về trạng thái ban đầu
        if game_idx < 2:
            for rec in reversed(records):
                state.undo_move(rec)
            assert len(state.history) == 0
            assert state.position_counts == {state.zobrist: 1}
