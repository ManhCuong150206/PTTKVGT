"""[GÓI 1] Unit test đồ thị bàn cờ 5x5 (25 đỉnh, 56 cạnh, đường chéo chẵn/lẻ)."""

import pytest


@pytest.mark.skip(reason="TODO [Gói 1]: bỏ skip sau khi cài xong src/core/board.py")
def test_graph_edges_and_degrees() -> None:
    # TODO [Gói 1]:
    # - tổng 56 cạnh (sum(len(ADJ[u])) // 2 == 56)
    # - tâm (12) và 6,8,16,18 có bậc 8
    # - trung điểm biên (2,10,14,22) có bậc 5
    # - góc (0,4,20,24) có bậc 3
    # - điểm lẻ bên trong (7,11,13,17) có bậc 4
    # - điểm lẻ trên biên có bậc 3
    # - mọi điểm lẻ có NEXT_POS hướng chéo == -1
    assert False
