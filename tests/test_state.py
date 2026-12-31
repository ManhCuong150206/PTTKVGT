"""[GÓI 1] Unit test khởi tạo ván đấu & tính toàn vẹn make_move / undo_move."""

from __future__ import annotations

import pytest

from src.core.constants import (
    BLUE,
    BLUE_GENERAL,
    BLUE_SOLDIER,
    EMPTY,
    RED,
    RED_GENERAL,
    RED_SOLDIER,
    V1_BLUE_GENERAL,
    V1_BLUE_SOLDIERS,
    V1_RED_GENERAL,
    V1_RED_SOLDIERS,
    V2_BLUE_GENERAL,
    V2_BLUE_SOLDIERS,
)
from src.core.state import Move, compute_zobrist, new_game


def test_new_game_v1_and_v2() -> None:
    s1 = new_game(version=1)
    assert s1.version == 1
    assert s1.turn == RED
    assert s1.board[V1_RED_GENERAL] == RED_GENERAL
    assert sum(1 for u in V1_RED_SOLDIERS if s1.board[u] == RED_SOLDIER) == 9
    assert s1.board[V1_BLUE_GENERAL] == BLUE_GENERAL
    assert sum(1 for u in V1_BLUE_SOLDIERS if s1.board[u] == BLUE_SOLDIER) == 9
    assert s1.board.count(EMPTY) == 5

    for slots in ((2, 6), (2, 8), (6, 8)):
        s2 = new_game(version=2, red_general_slots=slots)
        assert s2.version == 2
        assert s2.board[slots[0]] == RED_GENERAL
        assert s2.board[slots[1]] == RED_GENERAL
        assert s2.board.count(RED_GENERAL) == 2
        assert s2.board.count(RED_SOLDIER) == 0
        assert s2.board[V2_BLUE_GENERAL] == BLUE_GENERAL
        assert sum(1 for u in V2_BLUE_SOLDIERS if s2.board[u] == BLUE_SOLDIER) == 9
        assert s2.board[10] == EMPTY
        assert s2.board[14] == BLUE_SOLDIER

    with pytest.raises(ValueError):
        new_game(version=2, red_general_slots=None)
    with pytest.raises(ValueError):
        new_game(version=2, red_general_slots=(2, 2))
    with pytest.raises(ValueError):
        new_game(version=2, red_general_slots=(0, 2))


def test_make_move_and_undo_integrity() -> None:
    state = new_game(version=1)
    orig_board = state.board.copy()
    orig_z = state.zobrist
    orig_counts = state.position_counts.copy()

    # Nước thường: 6 -> 7
    m_quiet = Move(src=6, dst=7)
    rec1 = state.make_move(m_quiet)
    assert state.turn == BLUE
    assert state.halfmove_clock == 1
    assert state.board[6] == EMPTY and state.board[7] == RED_SOLDIER
    assert state.zobrist == compute_zobrist(state.board, state.turn, state.captured)

    # Nước ăn của Xanh không có sẵn đầu ván -> thử undo trước
    state.undo_move(rec1)
    assert state.board == orig_board
    assert state.turn == RED
    assert state.captured == {RED: 0, BLUE: 0}
    assert state.halfmove_clock == 0
    assert state.zobrist == orig_z
    assert state.position_counts == orig_counts
    assert state.history == []

    # Nước ăn: 2 -> 10 (ăn BLUE_SOLDIER ở ô 10)
    m_cap = Move(src=2, dst=10, is_capture=True, captured_piece=BLUE_SOLDIER)
    rec2 = state.make_move(m_cap)
    assert state.captured[RED] == 1
    assert state.halfmove_clock == 0
    assert state.board[2] == EMPTY and state.board[10] == RED_GENERAL
    assert state.zobrist == compute_zobrist(state.board, state.turn, state.captured)

    state.undo_move(rec2)
    assert state.board == orig_board
    assert state.turn == RED
    assert state.captured == {RED: 0, BLUE: 0}
    assert state.halfmove_clock == 0
    assert state.zobrist == orig_z
    assert state.position_counts == orig_counts
    assert state.history == []


def test_zobrist_differs_on_center_open_and_clone_is_independent() -> None:
    s1 = new_game(version=1)
    s2 = s1.clone()
    s2.captured[RED] = 1
    s2.zobrist = compute_zobrist(s2.board, s2.turn, s2.captured)

    assert s1.board == s2.board
    assert s1.turn == s2.turn
    assert s1.zobrist != s2.zobrist

    s2.make_move(Move(src=6, dst=7))
    assert s1.board[6] == RED_SOLDIER
    assert s1.turn == RED
