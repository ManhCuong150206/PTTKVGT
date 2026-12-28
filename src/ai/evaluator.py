from __future__ import annotations

from src.core.board import ADJ
from src.core.constants import (
    BLUE,
    CENTER,
    DEGREE_8_POINTS,
    GENERAL,
    RED,
    SOLDIER,
    enemy,
)
from src.core.rules import (
    count_mobility,
    generate_captures,
    is_general_threatened,
)
from src.core.state import GameState

WEIGHTS_V1: dict[str, float] = {
    "soldier": 100.0,
    "general": 1000.0,
    "mobility": 12.0,
    "board_control_mult": 1.0,
    "capture_threat": 45.0,
    "general_capture_mult": 5.0,
    "in_check": -70.0,
    "general_support": 10.0,
}

WEIGHTS_V2: dict[str, float] = {
    "soldier": 80.0,
    "general": 900.0,
    "mobility": 25.0,
    "board_control_mult": 1.4,
    "capture_threat": 60.0,
    "general_capture_mult": 5.0,
    "in_check": -120.0,
    "general_support": 30.0,
}

DEGREE_8_CORNERS = DEGREE_8_POINTS - {CENTER}  # {6, 8, 16, 18}


def _get_captured_count(state: GameState, side: int) -> int:
    captured = getattr(state, "captured", None)
    if isinstance(captured, dict):
        return int(captured.get(side, 0))
    if isinstance(captured, (list, tuple)):
        idx_side = 0 if side == RED else 1
        return int(captured[idx_side]) if len(captured) > idx_side else 0
    return 0


def _safe_mobility(state: GameState, side: int) -> int:
    try:
        return count_mobility(state, side)
    except NotImplementedError:
        return 0


def _safe_captures(state: GameState, side: int):
    try:
        return generate_captures(state, side)
    except NotImplementedError:
        return ()


def _safe_threatened(state: GameState, side: int) -> bool:
    try:
        return is_general_threatened(state, side)
    except NotImplementedError:
        return False


def _side_score(state: GameState, side: int) -> float:
    w = WEIGHTS_V2 if getattr(state, "version", 1) == 2 else WEIGHTS_V1
    board = state.board
    opp = enemy(side)

    soldiers = 0
    generals = 0
    center_bonus = 0.0
    deg8_bonus = 0.0
    support_bonus = 0.0

    for u, piece in enumerate(board):
        if piece == side * SOLDIER:
            soldiers += 1
            if u == CENTER:
                center_bonus += 35.0
            if u in DEGREE_8_CORNERS:
                deg8_bonus += 15.0
        elif piece == side * GENERAL:
            generals += 1
            for v in ADJ[u]:
                if board[v] * side > 0:
                    support_bonus += w["general_support"]

    captured_cnt = _get_captured_count(state, side)
    open_center_bonus = 40.0 if captured_cnt >= 1 else 0.0
    board_control = (open_center_bonus + center_bonus + deg8_bonus) * w["board_control_mult"]

    mobility = _safe_mobility(state, side) * w["mobility"]

    threat_score = 0.0
    enemy_general = opp * GENERAL
    for cap in _safe_captures(state, side):
        dst = getattr(cap, "dst", getattr(cap, "to_pos", None))
        if dst is not None and board[dst] == enemy_general:
            threat_score += w["capture_threat"] * w["general_capture_mult"]
        else:
            threat_score += w["capture_threat"]

    check_penalty = w["in_check"] if _safe_threatened(state, side) else 0.0

    return (
        soldiers * w["soldier"]
        + generals * w["general"]
        + mobility
        + board_control
        + threat_score
        + check_penalty
        + support_bonus
    )


def evaluate(state: GameState, root_side: int) -> float:
    """Hàm lượng giá đối xứng tổng bằng 0: evaluate(s, RED) == -evaluate(s, BLUE)."""
    return _side_score(state, root_side) - _side_score(state, enemy(root_side))
