"""[GÓI 5] Bộ 3 thế cờ mẫu (khai cuộc, trung cuộc, tàn cuộc) dùng chung cho benchmark."""

from __future__ import annotations

from src.core.state import GameState


def get_benchmark_positions() -> dict[str, GameState]:
    """Trả về dict tên thế cờ -> GameState cố định để đo công bằng."""
    # TODO [Gói 5]: trả về {"opening": ..., "midgame": ..., "endgame": ...}
    raise NotImplementedError("TODO [Gói 5]: cài đặt get_benchmark_positions")
