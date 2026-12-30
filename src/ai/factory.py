"""[GÓI 3] Factory tạo đối tượng AI theo mức độ khó."""

from __future__ import annotations

from src.ai.alphabeta import AlphaBetaAI, AlphaBetaOrderedAI
from src.ai.base import BaseAI
from src.ai.greedy import GreedyAI


def create_ai(level: str) -> BaseAI:
    """Tạo AI theo mức độ: 'easy' | 'medium' | 'hard'."""
    if level == "easy":
        return GreedyAI()
    if level == "medium":
        return AlphaBetaAI(depth=3)
    if level == "hard":
        return AlphaBetaOrderedAI(max_depth=5, time_limit_ms=1500.0)
    raise ValueError(
        f"Mức độ AI không hợp lệ: {level!r}. Chỉ chấp nhận 'easy', 'medium' hoặc 'hard'."
    )