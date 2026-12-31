from __future__ import annotations

import pytest

from src.ai.evaluator import evaluate
from src.ai.greedy import GreedyAI
from src.core.constants import BLUE, RED
from src.core.state import new_game


def test_evaluate_zero_sum_symmetry() -> None:
    state = new_game(version=1)
    assert evaluate(state, RED) == pytest.approx(-evaluate(state, BLUE))


def test_greedy_preserves_state() -> None:
    state = new_game(version=1)
    board_before = list(state.board)
    zobrist_before = state.zobrist

    ai = GreedyAI()
    move, stats = ai.choose_move(state)

    assert state.board == board_before
    assert state.zobrist == zobrist_before
    assert stats.nodes >= 0
    if move is not None:
        assert stats.nodes >= 1