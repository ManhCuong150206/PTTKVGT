"""[GÓI 2] Thuật toán Minimax thuần túy (Baseline đối chứng với Alpha-Beta)."""

from __future__ import annotations

from src.ai.base import BaseAI, SearchStats
from src.core.state import GameState, Move


class MinimaxAI(BaseAI):
    """Tìm kiếm Minimax đầy đủ tới độ sâu cố định (không cắt tỉa)."""

    def __init__(self, depth: int = 3) -> None:
        self.depth = depth
        self.name = f"Minimax (D={depth})"

    def choose_move(self, state: GameState) -> tuple[Move | None, SearchStats]:
        """Tìm nước đi tối ưu theo Minimax thuần ở độ sâu `self.depth`."""
        # TODO [Gói 2]:
        # - Thắng/thua dùng WIN_SCORE + depth (ưu tiên thắng sớm, thua muộn)
        # - Truyền sẵn legal_moves vào check_terminal để không sinh nước 2 lần
        # - Dùng make_move / undo_move, đếm đầy đủ stats.nodes và stats.time_ms
        raise NotImplementedError("TODO [Gói 2]: cài đặt MinimaxAI.choose_move")
