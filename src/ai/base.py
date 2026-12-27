"""[GÓI 2] Lớp trừu tượng BaseAI và cấu trúc thống kê tìm kiếm SearchStats."""

from __future__ import annotations

import random
from abc import ABC, abstractmethod
from dataclasses import dataclass

from src.core.constants import V2_GENERAL_SLOTS
from src.core.state import GameState, Move


@dataclass(slots=True)
class SearchStats:
    """Số liệu thống kê của một lần AI tìm nước đi."""

    nodes: int = 0
    cutoffs: int = 0
    time_ms: float = 0.0
    score: float = 0.0
    depth_reached: int = 0


class BaseAI(ABC):
    """Giao diện chung cho mọi chiến lược AI (Greedy, Minimax, Alpha-Beta)."""

    name: str = "BaseAI"

    @abstractmethod
    def choose_move(self, state: GameState) -> tuple[Move | None, SearchStats]:
        """Tìm nước đi tốt nhất cho `state.turn`. KHÔNG được làm hỏng `state` sau khi trả về."""

    def choose_general_slots(self) -> tuple[int, int]:
        """Chọn 2 trong 3 vị trí đặt Tướng Đỏ khi AI cầm Đỏ ở Phiên bản 2 (R8)."""
        a, b = random.sample(V2_GENERAL_SLOTS, 2)
        return (a, b) if a < b else (b, a)
