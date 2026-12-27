"""[GÓI 3] Thuật toán Alpha-Beta cơ bản & Alpha-Beta + Move Ordering (+ Iterative Deepening)."""

from __future__ import annotations

from src.ai.base import BaseAI, SearchStats
from src.core.state import GameState, Move


def order_moves(state: GameState, moves: list[Move]) -> list[Move]:
    """Sắp xếp thứ tự nước đi: Ăn Tướng > Ăn Quân > Vào tâm > Đỉnh bậc 8 > Thường."""
    # TODO [Gói 3]: sắp xếp giảm dần theo độ ưu tiên để kích hoạt cắt tỉa sớm
    raise NotImplementedError("TODO [Gói 3]: cài đặt order_moves")


class AlphaBetaAI(BaseAI):
    """Minimax kết hợp cắt tỉa Alpha-Beta cơ bản (Mức Trung bình)."""

    def __init__(self, depth: int = 3) -> None:
        self.depth = depth
        self.name = f"Alpha-Beta (D={depth})"

    def choose_move(self, state: GameState) -> tuple[Move | None, SearchStats]:
        """Tìm nước đi tối ưu bằng cắt tỉa Alpha-Beta (phải khớp điểm Minimax)."""
        # TODO [Gói 3]: đếm nodes, cutoffs, time_ms, score, depth_reached
        raise NotImplementedError("TODO [Gói 3]: cài đặt AlphaBetaAI.choose_move")


class AlphaBetaOrderedAI(BaseAI):
    """Alpha-Beta + Move Ordering + tùy chọn Iterative Deepening theo thời gian (Mức Khó)."""

    def __init__(self, max_depth: int = 5, time_limit_ms: float | None = 1500.0) -> None:
        self.max_depth = max_depth
        self.time_limit_ms = time_limit_ms
        self.name = f"Alpha-Beta Ordered (D<={max_depth})"

    def choose_move(self, state: GameState) -> tuple[Move | None, SearchStats]:
        """Tìm nước đi tốt nhất; nếu time_limit_ms is None thì duyệt cố định tới max_depth."""
        # TODO [Gói 3]:
        # - Khi time_limit_ms is None: duyệt đúng độ sâu max_depth (phục vụ test & benchmark)
        # - Khi time_limit_ms có giá trị: chạy Iterative Deepening D=1..max_depth tới khi hết giờ
        # - (Tùy chọn) thêm bảng chuyển vị Zobrist nếu kịp tiến độ
        raise NotImplementedError("TODO [Gói 3]: cài đặt AlphaBetaOrderedAI.choose_move")
