"""[GÓI 1] Unit test khởi tạo ván đấu & tính toàn vẹn make_move / undo_move."""

import pytest


@pytest.mark.skip(reason="TODO [Gói 1]: bỏ skip sau khi cài xong src/core/state.py")
def test_new_game_and_undo_integrity() -> None:
    # TODO [Gói 1]:
    # - kiểm tra new_game(1) và new_game(2, slots) với cả 3 cặp slot
    # - thực hiện make_move rồi undo_move -> board, turn, captured, halfmove_clock, zobrist, position_counts y hệt
    # - kiểm tra 2 thế cờ giống vị trí quân nhưng khác trạng thái mở tâm có zobrist khác nhau
    assert False
