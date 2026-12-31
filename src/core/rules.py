"""[GÓI 1] Bộ luật chơi Cờ Tướng Quân theo đúng quy ước R1–R7 (docs/RULES.md)."""

from __future__ import annotations

from enum import Enum

from src.core.board import ADJ, CAPTURE_LINES
from src.core.constants import (
    BLUE,
    CENTER,
    DRAW_HALFMOVE_LIMIT,
    EMPTY,
    GENERAL,
    RED,
    REPETITION_LIMIT,
    enemy,
)
from src.core.state import GameState, Move


class GameResult(Enum):
    """Kết quả trạng thái hiện tại của ván đấu."""

    ONGOING = 0
    RED_WIN = 1
    BLUE_WIN = 2
    DRAW = 3


def generate_captures(state: GameState, side: int) -> list[Move]:
    """Sinh mọi nước nhảy bắt quân hợp lệ của phe `side` (CHỈ dành cho Tướng)."""
    board = state.board
    general_piece = side * GENERAL
    moves: list[Move] = []

    for u, piece in enumerate(board):
        if piece != general_piece:
            continue
        for mid, dst in CAPTURE_LINES[u]:
            if board[mid] * side > 0:
                dst_piece = board[dst]
                if dst_piece * side < 0:
                    moves.append(
                        Move(
                            src=u,
                            dst=dst,
                            is_capture=True,
                            captured_piece=dst_piece,
                        )
                    )
    return moves


def generate_legal_moves(state: GameState) -> list[Move]:
    """Sinh toàn bộ nước đi hợp lệ của phe đang tới lượt (`state.turn`)."""
    side = state.turn
    board = state.board
    center_open = state.captured[side] >= 1
    moves: list[Move] = []

    for u, piece in enumerate(board):
        if piece * side <= 0:
            continue
        for v in ADJ[u]:
            if board[v] == EMPTY:
                if v == CENTER and not center_open:
                    continue
                moves.append(Move(src=u, dst=v))

    moves.extend(generate_captures(state, side))
    return moves


def count_mobility(state: GameState, side: int) -> int:
    """Đếm nhanh số nước đi hợp lệ của `side` (không tạo list Move, dùng cho evaluator)."""
    board = state.board
    center_open = state.captured[side] >= 1
    general_piece = side * GENERAL
    count = 0

    for u, piece in enumerate(board):
        if piece * side <= 0:
            continue
        for v in ADJ[u]:
            if board[v] == EMPTY and (v != CENTER or center_open):
                count += 1
        if piece == general_piece:
            for mid, dst in CAPTURE_LINES[u]:
                if board[mid] * side > 0 and board[dst] * side < 0:
                    count += 1

    return count


def count_generals(state: GameState, side: int) -> int:
    """Đếm số Tướng còn lại trên bàn của phe `side`."""
    general_piece = side * GENERAL
    return sum(1 for piece in state.board if piece == general_piece)


def is_general_threatened(state: GameState, side: int) -> bool:
    """Trả về True nếu có ít nhất 1 Tướng của `side` đang nằm trong tầm bị Tướng địch ăn (R2)."""
    opp = enemy(side)
    opp_general = opp * GENERAL
    my_general = side * GENERAL
    board = state.board

    for u, piece in enumerate(board):
        if piece != opp_general:
            continue
        for mid, dst in CAPTURE_LINES[u]:
            if board[mid] * opp > 0 and board[dst] == my_general:
                return True
    return False


def check_terminal(
    state: GameState,
    legal_moves: list[Move] | None = None,
) -> GameResult:
    """Kiểm tra kết thúc ván theo thứ tự: hết Tướng -> hết nước đi -> hòa (R5)."""
    if count_generals(state, RED) == 0:
        return GameResult.BLUE_WIN
    if count_generals(state, BLUE) == 0:
        return GameResult.RED_WIN

    if legal_moves is None:
        legal_moves = generate_legal_moves(state)
    if not legal_moves:
        return GameResult.BLUE_WIN if state.turn == RED else GameResult.RED_WIN

    if (
        state.halfmove_clock >= DRAW_HALFMOVE_LIMIT
        or state.position_counts.get(state.zobrist, 0) >= REPETITION_LIMIT
    ):
        return GameResult.DRAW

    return GameResult.ONGOING
