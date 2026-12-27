"""[GÓI 2] Hàm lượng giá tĩnh Heuristic H(S) cho cả Phiên bản 1 và Phiên bản 2.

Yêu cầu:
- Trả về số thực > 0 nếu `root_side` có lợi thế, < 0 nếu bất lợi.
- Đảm bảo tính đối xứng tổng bằng 0: evaluate(s, RED) == -evaluate(s, BLUE).
- Thiết kế 6 đặc trưng chiến thuật với 2 bộ trọng số riêng cho version 1 và version 2:
  f1: chênh lệch quân thường
  f2: chênh lệch Tướng
  f3: độ cơ động (dùng count_mobility)
  f4: thưởng mở khóa tâm + chiếm tâm (12) + đỉnh bậc 8 (6, 8, 16, 18)
  f5: đe dọa ăn quân / Tướng địch vs nguy cơ Tướng nhà bị ăn
  f6: đồng minh kề Tướng làm ngòi (Bản 2 thưởng mạnh khi 2 Tướng kề nhau)
"""

from __future__ import annotations

from src.core.state import GameState


def evaluate(state: GameState, root_side: int) -> float:
    """Đánh giá tĩnh thế cờ `state` theo góc nhìn của `root_side`."""
    # TODO [Gói 2]: cài đặt 6 đặc trưng và 2 bộ trọng số Bản 1 / Bản 2
    raise NotImplementedError("TODO [Gói 2]: cài đặt evaluate")
