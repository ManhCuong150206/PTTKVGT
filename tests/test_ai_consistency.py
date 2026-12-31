"""[GÓI 3] Kiểm chứng Alpha-Beta (và Alpha-Beta Ordered) trả về ĐÚNG điểm của Minimax thuần."""

from __future__ import annotations

import random

from src.ai.alphabeta import AlphaBetaAI, AlphaBetaOrderedAI
from src.ai.minimax import MinimaxAI
from src.core.constants import V2_GENERAL_SLOTS
from src.core.rules import GameResult, check_terminal, generate_legal_moves
from src.core.state import GameState, new_game


def _play_random_plies(state: GameState, plies: int, seed: int) -> GameState:
    """Đi ngẫu nhiên cố định tối đa `plies` nửa nước, dừng trước khi ván kết thúc."""
    rng = random.Random(seed)
    for _ in range(plies):
        legal_moves = generate_legal_moves(state)
        if check_terminal(state, legal_moves) != GameResult.ONGOING:
            break
        move = rng.choice(legal_moves)
        rec = state.make_move(move)
        if check_terminal(state) != GameResult.ONGOING:
            state.undo_move(rec)
            break
    return state


def _make_positions() -> list[GameState]:
    return [
        new_game(version=1),
        _play_random_plies(new_game(version=1), plies=5, seed=101),
        _play_random_plies(new_game(version=1), plies=12, seed=202),
        new_game(
            version=2,
            red_general_slots=(V2_GENERAL_SLOTS[0], V2_GENERAL_SLOTS[1]),
        ),
        _play_random_plies(
            new_game(
                version=2,
                red_general_slots=(V2_GENERAL_SLOTS[0], V2_GENERAL_SLOTS[2]),
            ),
            plies=9,
            seed=303,
        ),
        _play_random_plies(
            new_game(
                version=2,
                red_general_slots=(V2_GENERAL_SLOTS[1], V2_GENERAL_SLOTS[2]),
            ),
            plies=16,
            seed=404,
        ),
    ]

def test_alphabeta_matches_minimax() -> None:
    positions = _make_positions()
    assert len(positions) >= 5

    for idx, state in enumerate(positions):
        legal_moves = generate_legal_moves(state)
        assert check_terminal(state, legal_moves) == GameResult.ONGOING

        board_before = tuple(state.board)
        turn_before = state.turn
        zobrist_before = state.zobrist
        history_len_before = len(state.history)

        for depth in range(1, 5):
            mm_move, mm_stats = MinimaxAI(depth=depth).choose_move(state)
            ab_move, ab_stats = AlphaBetaAI(depth=depth).choose_move(state)
            abo_move, abo_stats = AlphaBetaOrderedAI(
                max_depth=depth, time_limit_ms=None
            ).choose_move(state)

            assert mm_move in legal_moves
            assert ab_move in legal_moves
            assert abo_move in legal_moves

            assert ab_stats.score == mm_stats.score, (
                f"pos={idx}, D={depth}: AB={ab_stats.score} != MM={mm_stats.score}"
            )
            assert abo_stats.score == mm_stats.score, (
                f"pos={idx}, D={depth}: ABO={abo_stats.score} != MM={mm_stats.score}"
            )
            assert ab_stats.nodes <= mm_stats.nodes, (
                f"pos={idx}, D={depth}: AB nodes={ab_stats.nodes} > MM nodes={mm_stats.nodes}"
            )
            assert abo_stats.nodes <= mm_stats.nodes, (
                f"pos={idx}, D={depth}: ABO nodes={abo_stats.nodes} > MM nodes={mm_stats.nodes}"
            )

            # Đảm bảo undo_move hoàn tác sạch sẽ, không làm hỏng bàn cờ gốc
            assert tuple(state.board) == board_before
            assert state.turn == turn_before
            assert state.zobrist == zobrist_before
            assert len(state.history) == history_len_before