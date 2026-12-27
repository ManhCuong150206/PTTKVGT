"""[GÓI 3] Factory tạo đối tượng AI theo mức độ khó."""

from __future__ import annotations

from src.ai.base import BaseAI


def create_ai(level: str) -> BaseAI:
    """Tạo AI theo mức độ: 'easy' | 'medium' | 'hard'."""
    # TODO [Gói 3]:
    # - 'easy'   -> GreedyAI()
    # - 'medium' -> AlphaBetaAI(depth=3)
    # - 'hard'   -> AlphaBetaOrderedAI(max_depth=5, time_limit_ms=1500.0)
    raise NotImplementedError("TODO [Gói 3]: cài đặt create_ai")
