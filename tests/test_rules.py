"""[GÓI 1] Bộ 13 Test Cases kiểm thử luật chơi & trường hợp biên (docs/RULES.md)."""

import pytest


@pytest.mark.skip(reason="TODO [Gói 1]: bỏ skip và triển khai đủ TC01–TC13 sau khi cài rules.py")
def test_rules_tc01_to_tc13() -> None:
    # TODO [Gói 1] Tách thành từng hàm test riêng:
    # TC01: Đầu ván Bản 1, Đỏ có đúng 7 nước (6 thường + ăn 2->10)
    # TC02: Đầu ván, không được đi vào tâm (12)
    # TC03: Sau khi Đỏ ăn 1 quân, quân kề tâm đi được vào 12
    # TC04: Tướng ăn ngang/dọc qua quân nhà
    # TC05: Tướng ăn chéo tại điểm chẵn (6->18 qua 12)
    # TC06: Tướng ở điểm lẻ không ăn chéo được
    # TC07: Quân thường không ăn được
    # TC08: Giữa Tướng và địch là ô trống hoặc quân địch -> không ăn được
    # TC09: Bản 2: Tướng Đỏ nhảy qua Tướng Đỏ ăn Quân Xanh (R1)
    # TC10: Tướng ăn Tướng cuối cùng -> check_terminal báo thắng (R2)
    # TC11: Hết nước đi -> phe đang đi thua
    # TC12: 60 nửa lượt không ăn / lặp thế 3 lần -> DRAW (R5)
    # TC13: Tướng nhảy ăn đáp vào tâm khi captured == 0 -> hợp lệ (R4)
    assert False
