"""Hằng số dùng chung cho toàn bộ trò chơi Cờ Tướng Quân (Leader khóa sẵn)."""

# Mã hóa quân cờ (dấu = phe; trị tuyệt đối = loại quân)
EMPTY = 0
RED_SOLDIER = 1
RED_GENERAL = 2
BLUE_SOLDIER = -1
BLUE_GENERAL = -2

# Mã phe & loại quân
RED = 1
BLUE = -1
SOLDIER = 1
GENERAL = 2

# Kích thước bàn cờ 5x5 -> chỉ số phẳng 0..24
BOARD_SIZE = 5
N_POINTS = 25
CENTER = 12  # (2, 2)

# Các đỉnh đặt 2 Tướng Đỏ ở Phiên bản 2 (dấu '?' trong đề)
V2_GENERAL_SLOTS: tuple[int, int, int] = (2, 6, 8)  # (0,2), (1,1), (1,3)

# Tọa độ khởi tạo chuẩn (đối chiếu Hình 2a & Hình 2b đề PDF)
V1_RED_GENERAL = 2
V1_RED_SOLDIERS: tuple[int, ...] = (0, 1, 3, 4, 5, 6, 8, 9, 14)
V1_BLUE_GENERAL = 22
V1_BLUE_SOLDIERS: tuple[int, ...] = (10, 15, 16, 18, 19, 20, 21, 23, 24)

V2_BLUE_GENERAL = 22
V2_BLUE_SOLDIERS: tuple[int, ...] = (14, 15, 16, 18, 19, 20, 21, 23, 24)

# Quy ước hòa (R5) và điểm thắng tuyệt đối trong tìm kiếm AI
DRAW_HALFMOVE_LIMIT = 60
REPETITION_LIMIT = 3
WIN_SCORE = 100_000

# 8 hướng: N, NE, E, SE, S, SW, W, NW
DIRECTIONS: tuple[tuple[int, int], ...] = (
    (-1, 0),
    (-1, 1),
    (0, 1),
    (1, 1),
    (1, 0),
    (1, -1),
    (0, -1),
    (-1, -1),
)

# Các đỉnh bậc 8 (tâm và 4 tâm góc phần tư — dùng cho Move Ordering & Heuristic)
DEGREE_8_POINTS: frozenset[int] = frozenset((6, 8, 12, 16, 18))


def idx(r: int, c: int) -> int:
    """Chuyển tọa độ (hàng, cột) sang chỉ số 1D trong [0..24]."""
    return BOARD_SIZE * r + c


def rc(i: int) -> tuple[int, int]:
    """Chuyển chỉ số 1D sang tọa độ (hàng, cột)."""
    return divmod(i, BOARD_SIZE)


def enemy(side: int) -> int:
    """Trả về phe đối phương (RED <-> BLUE)."""
    return -side
