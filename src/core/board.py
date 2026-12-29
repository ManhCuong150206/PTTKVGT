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

from src.core.constants import (
    BLUE,
    BOARD_SIZE,
    DIRECTIONS,
    EMPTY,
    N_POINTS,
    RED,
    idx,
    rc,
)


def has_diagonal(u: int) -> bool:
    """Trả về True nếu giao điểm u có đường chéo (khi r + c chẵn)."""
    r, c = rc(u)
    return (r + c) % 2 == 0


def _build_graph_tables() -> tuple[
    tuple[tuple[int, ...], ...],
    tuple[tuple[int, ...], ...],
    tuple[tuple[tuple[int, int], ...], ...],
]:
    """Dựng 3 bảng tĩnh ADJ, NEXT_POS, CAPTURE_LINES cho bàn cờ 5x5."""
    next_pos_list: list[tuple[int, ...]] = []
    adj_list: list[tuple[int, ...]] = []

    for u in range(N_POINTS):
        r, c = rc(u)
        diag = has_diagonal(u)
        row_next: list[int] = []
        row_adj: list[int] = []
        for dr, dc in DIRECTIONS:
            if dr != 0 and dc != 0 and not diag:
                nxt = -1
            else:
                nr, nc = r + dr, c + dc
                nxt = idx(nr, nc) if 0 <= nr < BOARD_SIZE and 0 <= nc < BOARD_SIZE else -1
            row_next.append(nxt)
            if nxt != -1:
                row_adj.append(nxt)
        next_pos_list.append(tuple(row_next))
        adj_list.append(tuple(row_adj))

    capture_lines_list: list[tuple[tuple[int, int], ...]] = []
    for u in range(N_POINTS):
        lines: list[tuple[int, int]] = []
        for d in range(len(DIRECTIONS)):
            mid = next_pos_list[u][d]
            if mid == -1:
                continue
            dst = next_pos_list[mid][d]
            if dst != -1:
                lines.append((mid, dst))
        capture_lines_list.append(tuple(lines))

    return tuple(adj_list), tuple(next_pos_list), tuple(capture_lines_list)


def _build_zobrist_tables(seed: int = 20261227) -> tuple[
    tuple[tuple[int, ...], ...],
    int,
    dict[int, int],
]:
    """Sinh khóa Zobrist 64-bit cố định cho quân cờ, lượt đi và trạng thái mở tâm."""
    rng = random.Random(seed)
    piece_keys: list[tuple[int, ...]] = []
    for _ in range(N_POINTS):
        # piece + 2 ánh xạ (-2, -1, 0, 1, 2) -> (0, 1, 2, 3, 4); ô trống giữ khóa 0
        row = tuple(0 if p == EMPTY else rng.getrandbits(64) for p in (-2, -1, 0, 1, 2))
        piece_keys.append(row)

    turn_key = rng.getrandbits(64)
    center_open_keys = {
        RED: rng.getrandbits(64),
        BLUE: rng.getrandbits(64),
    }
    return tuple(piece_keys), turn_key, center_open_keys


ADJ, NEXT_POS, CAPTURE_LINES = _build_graph_tables()
ZOBRIST_PIECE, ZOBRIST_TURN, ZOBRIST_CENTER_OPEN = _build_zobrist_tables()
