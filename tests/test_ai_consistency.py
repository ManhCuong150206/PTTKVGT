"""[GÓI 3] Kiểm chứng Alpha-Beta (và Alpha-Beta Ordered) trả về ĐÚNG điểm của Minimax thuần."""

import pytest


@pytest.mark.skip(reason="TODO [Gói 3]: bỏ skip sau khi cài alphabeta.py")
def test_alphabeta_matches_minimax() -> None:
    # TODO [Gói 3]:
    # - Trên >= 5 thế cờ, D = 1..4: score(AlphaBeta) == score(Minimax)
    # - score(AlphaBetaOrdered, time_limit_ms=None) == score(Minimax)
    # - stats.nodes của Alpha-Beta <= Minimax
    assert False
