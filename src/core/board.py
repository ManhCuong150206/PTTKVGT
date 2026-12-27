"""[GÓI 1] Đồ thị bàn cờ 5x5 (25 đỉnh, 56 cạnh) và bảng khóa Zobrist.

Nhiệm vụ Gói 1:
- Cài đặt has_diagonal(u): True khi (r + c) % 2 == 0.
- Dựng các bảng tĩnh tiền tính toán 1 lần khi import:
  * ADJ[25]           : tuple[tuple[int, ...], ...]
  * NEXT_POS[25][8]   : tuple[tuple[int, ...], ...] (-1 nếu không có cạnh)
  * CAPTURE_LINES[25] : tuple[tuple[tuple[int, int], ...], ...] các cặp (mid, dst)
- Dựng bảng khóa Zobrist 64-bit với seed cố định (gồm piece, turn, center_open).
"""

from __future__ import annotations

import random

from src.core.constants import BLUE, DIRECTIONS, N_POINTS, RED, rc


def has_diagonal(u: int) -> bool:
    """Trả về True nếu giao điểm u có đường chéo (khi r + c chẵn)."""
    # TODO [Gói 1]: return (r + c) % 2 == 0
    raise NotImplementedError("TODO [Gói 1]: cài đặt has_diagonal")


def _build_graph_tables() -> tuple[
    tuple[tuple[int, ...], ...],
    tuple[tuple[int, ...], ...],
    tuple[tuple[tuple[int, int], ...], ...],
]:
    """Dựng 3 bảng tĩnh ADJ, NEXT_POS, CAPTURE_LINES cho bàn cờ 5x5."""
    # TODO [Gói 1]: duyệt u in 0..24, d in 0..7 theo DIRECTIONS
    # Lưu ý: hướng chéo (dr != 0 and dc != 0) chỉ hợp lệ khi has_diagonal(u)
    raise NotImplementedError("TODO [Gói 1]: cài đặt _build_graph_tables")


def _build_zobrist_tables(seed: int = 20261227) -> tuple[
    tuple[tuple[int, ...], ...],
    int,
    dict[int, int],
]:
    """Sinh khóa Zobrist 64-bit cố định cho quân cờ, lượt đi và trạng thái mở tâm."""
    # TODO [Gói 1]: dùng random.Random(seed).getrandbits(64)
    # Gợi ý ánh xạ piece -> index 0..4 bằng piece + 2
    raise NotImplementedError("TODO [Gói 1]: cài đặt _build_zobrist_tables")


# TODO [Gói 1]: Bỏ comment 2 dòng dưới khi đã cài xong 2 hàm build ở trên
ADJ: tuple[tuple[int, ...], ...] = ()
NEXT_POS: tuple[tuple[int, ...], ...] = ()
CAPTURE_LINES: tuple[tuple[tuple[int, int], ...], ...] = ()
ZOBRIST_PIECE: tuple[tuple[int, ...], ...] = ()
ZOBRIST_TURN: int = 0
ZOBRIST_CENTER_OPEN: dict[int, int] = {RED: 0, BLUE: 0}
