"""[GÓI 2] Unit test hàm lượng giá H(S), GreedyAI và tính bảo toàn state."""

import pytest


@pytest.mark.skip(reason="TODO [Gói 2]: bỏ skip sau khi cài evaluator.py, greedy.py, minimax.py")
def test_evaluator_symmetry_and_greedy() -> None:
    # TODO [Gói 2]:
    # - evaluate(s, RED) == -evaluate(s, BLUE)
    # - GreedyAI chọn nước ăn Tướng khi có
    # - choose_move không làm hỏng state (so sánh zobrist và board trước/sau)
    assert False
