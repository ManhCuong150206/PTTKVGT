"""[GÓI 1] Biểu diễn nước đi, bản ghi hoàn tác và trạng thái ván cờ GameState.

Quy tắc:
- make_move / undo_move sửa tại chỗ (O(1)), TUYỆT ĐỐI không dùng copy.deepcopy.
- clone() CHỈ dùng khi gửi bản sao trạng thái sang QThread cho AI.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from src.core.constants import (
    BLUE,
    EMPTY,
    N_POINTS,
    RED,
)


@dataclass(slots=True, frozen=True)
class Move:
    """Biểu diễn một nước đi từ src tới dst."""

    src: int
    dst: int
    is_capture: bool = False
    captured_piece: int = EMPTY


@dataclass(slots=True)
class UndoRecord:
    """Bản ghi tối thiểu để hoàn tác một nước đi trong O(1)."""

    move: Move
    moved_piece: int
    prev_halfmove: int
    prev_zobrist: int


@dataclass(slots=True)
class GameState:
    """Trạng thái đầy đủ của một ván Cờ Tướng Quân."""

    board: list[int] = field(default_factory=lambda: [EMPTY] * N_POINTS)
    turn: int = RED
    captured: dict[int, int] = field(default_factory=lambda: {RED: 0, BLUE: 0})
    version: int = 1
    halfmove_clock: int = 0
    zobrist: int = 0
    position_counts: dict[int, int] = field(default_factory=dict)
    history: list[UndoRecord] = field(default_factory=list)

    def make_move(self, move: Move) -> UndoRecord:
        """Thực hiện nước đi tại chỗ và trả về UndoRecord để hoàn tác."""
        # TODO [Gói 1]:
        # 1. Lưu UndoRecord(move, moved_piece, prev_halfmove, prev_zobrist)
        # 2. Cập nhật board[dst], board[src] = EMPTY
        # 3. Nếu move.is_capture: tăng captured[side], reset halfmove_clock = 0
        #    Ngược lại: halfmove_clock += 1
        # 4. Cập nhật zobrist (quân đi, quân bị ăn nếu có, mở tâm lần đầu, đổi lượt)
        # 5. Đổi turn, tăng position_counts[zobrist], push UndoRecord vào history
        raise NotImplementedError("TODO [Gói 1]: cài đặt GameState.make_move")

    def undo_move(self, record: UndoRecord) -> None:
        """Hoàn tác nước đi tại chỗ, khôi phục trạng thái giống hệt trước make_move."""
        # TODO [Gói 1]:
        # 1. Giảm position_counts[self.zobrist] (xóa key nếu == 0)
        # 2. Khôi phục board, turn, captured, halfmove_clock, zobrist
        # 3. Pop record khỏi history (nếu history không rỗng và cuối khớp record)
        raise NotImplementedError("TODO [Gói 1]: cài đặt GameState.undo_move")

    def clone(self) -> GameState:
        """Tạo bản sao độc lập (CHỈ dùng khi gửi sang QThread hoặc benchmark)."""
        # TODO [Gói 1]: sao chép list/dict nông (nhanh hơn nhiều so với deepcopy)
        raise NotImplementedError("TODO [Gói 1]: cài đặt GameState.clone")


def new_game(
    version: int = 1,
    red_general_slots: tuple[int, int] | None = None,
) -> GameState:
    """Khởi tạo ván cờ mới đúng tọa độ Phiên bản 1 hoặc Phiên bản 2 (docs/RULES.md)."""
    # TODO [Gói 1]:
    # - version == 1: đặt quân theo V1_RED_GENERAL, V1_RED_SOLDIERS, V1_BLUE_*
    # - version == 2: kiểm tra red_general_slots có 2 đỉnh phân biệt thuộc V2_GENERAL_SLOTS
    #                 đặt quân Xanh theo V2_BLUE_*
    # - tính zobrist ban đầu và khởi tạo position_counts = {zobrist: 1}
    raise NotImplementedError("TODO [Gói 1]: cài đặt new_game")
