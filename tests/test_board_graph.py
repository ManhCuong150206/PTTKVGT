"""[GÓI 1] Unit test đồ thị bàn cờ 5x5 (25 đỉnh, 56 cạnh, đường chéo chẵn/lẻ)."""

from __future__ import annotations

from src.core.board import ADJ, CAPTURE_LINES, NEXT_POS, has_diagonal
from src.core.constants import BOARD_SIZE, CENTER, DIRECTIONS, N_POINTS, rc


def test_graph_edges_and_degrees() -> None:
    assert len(ADJ) == N_POINTS
    assert len(NEXT_POS) == N_POINTS
    assert len(CAPTURE_LINES) == N_POINTS

    # Tổng số cạnh của đồ thị vô hướng là 56
    assert sum(len(ADJ[u]) for u in range(N_POINTS)) // 2 == 56

    # Tính đối xứng: v trong ADJ[u] <-> u trong ADJ[v]
    for u in range(N_POINTS):
        for v in ADJ[u]:
            assert u in ADJ[v]

    # Bậc từng nhóm đỉnh
    for u in (CENTER, 6, 8, 16, 18):
        assert len(ADJ[u]) == 8
    for u in (2, 10, 14, 22):
        assert len(ADJ[u]) == 5
    for u in (0, 4, 20, 24):
        assert len(ADJ[u]) == 3
    for u in (7, 11, 13, 17):
        assert len(ADJ[u]) == 4
    for u in (1, 3, 5, 9, 15, 19, 21, 23):
        assert len(ADJ[u]) == 3


def test_diagonal_rules_and_capture_lines() -> None:
    for u in range(N_POINTS):
        r, c = rc(u)
        expected_diag = (r + c) % 2 == 0
        assert has_diagonal(u) is expected_diag

        for d, (dr, dc) in enumerate(DIRECTIONS):
            if dr != 0 and dc != 0 and not expected_diag:
                assert NEXT_POS[u][d] == -1
            else:
                nr, nc = r + dr, c + dc
                if 0 <= nr < BOARD_SIZE and 0 <= nc < BOARD_SIZE:
                    assert NEXT_POS[u][d] == nr * BOARD_SIZE + nc
                else:
                    assert NEXT_POS[u][d] == -1

    # Điểm lẻ (1) không có đường nhảy chéo tới (13)
    assert (7, 13) not in CAPTURE_LINES[1]
    # Điểm chẵn (6) có đường nhảy chéo (12, 18)
    assert (12, 18) in CAPTURE_LINES[6]
