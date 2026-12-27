"""[GÓI 2] Chiến lược Tham lam 1 bước (GreedyAI — Mức Dễ & đối chứng)."""

from __future__ import annotations

from src.ai.base import BaseAI, SearchStats
from src.core.state import GameState, Move


class GreedyAI(BaseAI):
    """Duyệt độ sâu 1, chọn nước có giá trị hàm lượng giá cao nhất."""

    name = "Greedy (Dễ)"

    def choose_move(self, state: GameState) -> tuple[Move | None, SearchStats]:
        """Chọn nước đi tốt nhất ở độ sâu 1 (hòa điểm thì chọn ngẫu nhiên nhẹ)."""
        # TODO [Gói 2]: dùng make_move / evaluate / undo_move; đo time_ms và nodes
        raise NotImplementedError("TODO [Gói 2]: cài đặt GreedyAI.choose_move")
