"""[GÓI 1] Bộ luật chơi Cờ Tướng Quân theo đúng quy ước R1–R7 (docs/RULES.md)."""

from __future__ import annotations

from enum import Enum

from src.core.state import GameState, Move


class GameResult(Enum):
    """Kết quả trạng thái hiện tại của ván đấu."""

    ONGOING = 0
    RED_WIN = 1
    BLUE_WIN = 2
    DRAW = 3


def generate_captures(state: GameState, side: int) -> list[Move]:
    """Sinh mọi nước nhảy bắt quân hợp lệ của phe `side` (CHỈ dành cho Tướng)."""
    # TODO [Gói 1]: duyệt CAPTURE_LINES[u] với các đỉnh chứa Tướng của `side`
    # R1: quân giữa là bất kỳ quân cùng phe (piece * side > 0)
    # R4: được phép đáp vào tâm (12) dù captured == 0
    raise NotImplementedError("TODO [Gói 1]: cài đặt generate_captures")


def generate_legal_moves(state: GameState) -> list[Move]:
    """Sinh toàn bộ nước đi hợp lệ của phe đang tới lượt (`state.turn`)."""
    # TODO [Gói 1]:
    # 1. Nước đi thường tới ô trống kề trong ADJ[u]; nếu v == CENTER thì cần captured[side] >= 1
    # 2. Nước bắt quân từ generate_captures(state, side)
    raise NotImplementedError("TODO [Gói 1]: cài đặt generate_legal_moves")


def count_mobility(state: GameState, side: int) -> int:
    """Đếm nhanh số nước đi hợp lệ của `side` (không tạo list Move, dùng cho evaluator)."""
    # TODO [Gói 1]: đếm trực tiếp số ô trống kề hợp lệ + số thế bắt hợp lệ
    raise NotImplementedError("TODO [Gói 1]: cài đặt count_mobility")


def count_generals(state: GameState, side: int) -> int:
    """Đếm số Tướng còn lại trên bàn của phe `side`."""
    # TODO [Gói 1]: đếm ô có piece == side * GENERAL
    raise NotImplementedError("TODO [Gói 1]: cài đặt count_generals")


def is_general_threatened(state: GameState, side: int) -> bool:
    """Trả về True nếu có ít nhất 1 Tướng của `side` đang nằm trong tầm bị Tướng địch ăn (R2)."""
    # TODO [Gói 1]: kiểm tra generate_captures(state, enemy(side)) có nhắm vào Tướng của `side` không
    raise NotImplementedError("TODO [Gói 1]: cài đặt is_general_threatened")


def check_terminal(
    state: GameState,
    legal_moves: list[Move] | None = None,
) -> GameResult:
    """Kiểm tra kết thúc ván theo thứ tự: hết Tướng -> hết nước đi -> hòa (R5)."""
    # TODO [Gói 1]:
    # 1. count_generals(RED) == 0 -> BLUE_WIN; count_generals(BLUE) == 0 -> RED_WIN
    # 2. Nếu legal_moves is None thì tự gọi generate_legal_moves(state)
    #    len(legal_moves) == 0 -> phe đang đi thua
    # 3. halfmove_clock >= DRAW_HALFMOVE_LIMIT hoặc position_counts[zobrist] >= REPETITION_LIMIT -> DRAW
    # 4. Ngược lại -> ONGOING
    raise NotImplementedError("TODO [Gói 1]: cài đặt check_terminal")
