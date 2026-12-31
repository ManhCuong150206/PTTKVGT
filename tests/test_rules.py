"""[GÓI 1] Bộ 13 Test Cases kiểm thử luật chơi & trường hợp biên (docs/RULES.md)."""

from __future__ import annotations

from src.core.constants import (
    BLUE,
    BLUE_GENERAL,
    BLUE_SOLDIER,
    CENTER,
    DRAW_HALFMOVE_LIMIT,
    EMPTY,
    RED,
    RED_GENERAL,
    RED_SOLDIER,
)
from src.core.rules import (
    GameResult,
    check_terminal,
    generate_captures,
    generate_legal_moves,
    is_general_threatened,
)
from src.core.state import GameState, Move, compute_zobrist, new_game


def _custom_state(
    pieces: dict[int, int],
    turn: int = RED,
    captured: dict[int, int] | None = None,
    version: int = 1,
    halfmove_clock: int = 0,
) -> GameState:
    board = [EMPTY] * 25
    for pos, piece in pieces.items():
        board[pos] = piece
    cap = {RED: 0, BLUE: 0} if captured is None else captured.copy()
    z = compute_zobrist(board, turn, cap)
    return GameState(
        board=board,
        turn=turn,
        captured=cap,
        version=version,
        halfmove_clock=halfmove_clock,
        zobrist=z,
        position_counts={z: 1},
        history=[],
    )


def test_tc01_v1_opening_moves_count_and_list() -> None:
    """TC01: Đầu ván Bản 1, Đỏ có đúng 7 nước (6 thường + ăn 2->10)."""
    state = new_game(version=1)
    moves = generate_legal_moves(state)
    assert len(moves) == 7

    pairs = {(m.src, m.dst, m.is_capture) for m in moves}
    expected = {
        (2, 7, False),
        (6, 7, False),
        (8, 7, False),
        (6, 11, False),
        (8, 13, False),
        (14, 13, False),
        (2, 10, True),
    }
    assert pairs == expected


def test_tc02_center_locked_at_start() -> None:
    """TC02: Đầu ván, không được đi thường vào tâm (12)."""
    state = new_game(version=1)
    moves = generate_legal_moves(state)
    assert all(m.dst != CENTER for m in moves)


def test_tc03_center_unlocked_after_capture() -> None:
    """TC03: Sau khi Đỏ ăn 1 quân, quân kề tâm đi được vào 12."""
    state = new_game(version=1)
    cap_move = Move(src=2, dst=10, is_capture=True, captured_piece=BLUE_SOLDIER)
    state.make_move(cap_move)
    assert state.captured[RED] == 1

    # Lượt Xanh đi 1 nước thường bất kỳ (vd: 22 -> 17)
    blue_move = next(m for m in generate_legal_moves(state) if not m.is_capture)
    state.make_move(blue_move)

    # Tới lượt Đỏ: quân ở 6 và 8 đều vào được tâm 12
    red_moves = generate_legal_moves(state)
    assert any(m.src == 6 and m.dst == CENTER and not m.is_capture for m in red_moves)
    assert any(m.src == 8 and m.dst == CENTER and not m.is_capture for m in red_moves)


def test_tc04_general_orthogonal_capture_leaves_middle_piece() -> None:
    """TC04: Tướng ăn ngang/dọc qua quân nhà; captured tăng 1, quân giữa đứng yên."""
    state = _custom_state(
        {
            2: RED_GENERAL,
            7: RED_SOLDIER,
            12: BLUE_SOLDIER,
            22: BLUE_GENERAL,
        },
        turn=RED,
    )
    caps = generate_captures(state, RED)
    assert Move(src=2, dst=12, is_capture=True, captured_piece=BLUE_SOLDIER) in caps

    cap = Move(src=2, dst=12, is_capture=True, captured_piece=BLUE_SOLDIER)
    state.make_move(cap)
    assert state.captured[RED] == 1
    assert state.board[2] == EMPTY
    assert state.board[7] == RED_SOLDIER
    assert state.board[12] == RED_GENERAL


def test_tc05_general_diagonal_capture_on_even_point() -> None:
    """TC05: Tướng ăn chéo tại điểm chẵn (6 -> 18 qua 12)."""
    state = _custom_state(
        {
            6: RED_GENERAL,
            12: RED_SOLDIER,
            18: BLUE_SOLDIER,
            22: BLUE_GENERAL,
        },
        turn=RED,
    )
    caps = generate_captures(state, RED)
    assert Move(src=6, dst=18, is_capture=True, captured_piece=BLUE_SOLDIER) in caps


def test_tc06_general_cannot_capture_diagonally_from_odd_point() -> None:
    """TC06: Tướng ở điểm lẻ (1) thử ăn chéo 1 -> 7 -> 13 -> không sinh nước."""
    state = _custom_state(
        {
            1: RED_GENERAL,
            7: RED_SOLDIER,
            13: BLUE_SOLDIER,
            22: BLUE_GENERAL,
        },
        turn=RED,
    )
    caps = generate_captures(state, RED)
    assert all(not (m.src == 1 and m.dst == 13) for m in caps)
    assert caps == []


def test_tc07_soldier_cannot_capture() -> None:
    """TC07: Quân thường thẳng hàng quân nhà + quân địch không được ăn."""
    state = _custom_state(
        {
            0: RED_GENERAL,
            2: RED_SOLDIER,
            7: RED_SOLDIER,
            12: BLUE_SOLDIER,
            22: BLUE_GENERAL,
        },
        turn=RED,
    )
    moves = generate_legal_moves(state)
    assert all(not m.is_capture for m in moves)


def test_tc08_no_capture_across_empty_or_enemy_middle() -> None:
    """TC08: Ở giữa là ô trống hoặc quân địch -> không được ăn."""
    state_empty_mid = _custom_state(
        {
            2: RED_GENERAL,
            12: BLUE_SOLDIER,
            22: BLUE_GENERAL,
        },
        turn=RED,
    )
    assert generate_captures(state_empty_mid, RED) == []

    state_enemy_mid = _custom_state(
        {
            2: RED_GENERAL,
            7: BLUE_SOLDIER,
            12: BLUE_SOLDIER,
            22: BLUE_GENERAL,
        },
        turn=RED,
    )
    assert generate_captures(state_enemy_mid, RED) == []


def test_tc09_v2_general_jumps_over_friendly_general_r1() -> None:
    """TC09: Bản 2: Tướng Đỏ nhảy qua Tướng Đỏ ăn Quân Xanh (R1)."""
    state = _custom_state(
        {
            2: RED_GENERAL,
            6: RED_GENERAL,
            10: BLUE_SOLDIER,
            22: BLUE_GENERAL,
        },
        turn=RED,
        version=2,
    )
    caps = generate_captures(state, RED)
    assert Move(src=2, dst=10, is_capture=True, captured_piece=BLUE_SOLDIER) in caps


def test_tc10_capture_last_general_wins_r2_r3() -> None:
    """TC10: Tướng ăn Tướng cuối cùng -> check_terminal báo thắng (R2, R3)."""
    # Bản 1: mất Tướng duy nhất -> thua ngay
    s1 = _custom_state(
        {
            2: RED_GENERAL,
            7: RED_SOLDIER,
            12: BLUE_GENERAL,
        },
        turn=RED,
    )
    assert is_general_threatened(s1, BLUE) is True
    cap = Move(src=2, dst=12, is_capture=True, captured_piece=BLUE_GENERAL)
    s1.make_move(cap)
    assert check_terminal(s1) == GameResult.RED_WIN

    # Bản 2: mất 1 Tướng vẫn ONGOING, mất cả 2 mới thua
    s2 = _custom_state(
        {
            2: RED_GENERAL,
            8: RED_GENERAL,
            13: BLUE_SOLDIER,
            18: BLUE_GENERAL,
        },
        turn=BLUE,
        version=2,
    )
    s2.make_move(Move(src=18, dst=8, is_capture=True, captured_piece=RED_GENERAL))
    assert check_terminal(s2) == GameResult.ONGOING


def test_tc11_no_legal_moves_loses() -> None:
    """TC11: Phe đang đi không còn nước hợp lệ -> phe đó thua."""
    # Đỏ chỉ còn 1 Tướng ở góc 0, bị chặn bởi Xanh ở 1, 5, 6 (không có ngòi để ăn)
    state = _custom_state(
        {
            0: RED_GENERAL,
            1: BLUE_SOLDIER,
            5: BLUE_SOLDIER,
            6: BLUE_SOLDIER,
            24: BLUE_GENERAL,
        },
        turn=RED,
    )
    assert generate_legal_moves(state) == []
    assert check_terminal(state) == GameResult.BLUE_WIN


def test_tc12_draw_halfmove_60_and_threefold_repetition_r5() -> None:
    """TC12: 60 nửa lượt không ăn hoặc lặp thế 3 lần -> DRAW (R5)."""
    # 60 nửa lượt không ăn
    s_half = _custom_state(
        {
            0: RED_GENERAL,
            24: BLUE_GENERAL,
        },
        turn=RED,
        halfmove_clock=DRAW_HALFMOVE_LIMIT,
    )
    assert check_terminal(s_half) == GameResult.DRAW

    # Lặp thế 3 lần bằng cách đi qua đi lại 2 quân Tướng
    s_rep = _custom_state(
        {
            0: RED_GENERAL,
            24: BLUE_GENERAL,
        },
        turn=RED,
    )
    # Ban đầu count == 1; lặp chu kỳ 4 nước hai lần -> lần thứ 3 ở thế đầu
    cycle = [
        Move(src=0, dst=1),
        Move(src=24, dst=23),
        Move(src=1, dst=0),
        Move(src=23, dst=24),
    ]
    for _ in range(2):
        for m in cycle:
            s_rep.make_move(m)
    assert s_rep.position_counts[s_rep.zobrist] == 3
    assert check_terminal(s_rep) == GameResult.DRAW


def test_tc13_capture_landing_on_center_when_locked_r4() -> None:
    """TC13: Tướng nhảy ăn đáp vào tâm (12) khi captured == 0 -> hợp lệ (R4)."""
    state = _custom_state(
        {
            2: RED_GENERAL,
            7: RED_SOLDIER,
            CENTER: BLUE_SOLDIER,
            22: BLUE_GENERAL,
        },
        turn=RED,
        captured={RED: 0, BLUE: 0},
    )
    moves = generate_legal_moves(state)
    cap_center = Move(src=2, dst=CENTER, is_capture=True, captured_piece=BLUE_SOLDIER)
    assert cap_center in moves
    state.make_move(cap_center)
    assert state.captured[RED] == 1
    assert state.board[CENTER] == RED_GENERAL
