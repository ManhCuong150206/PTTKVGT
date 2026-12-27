"""[GÓI 5] SidebarWidget — bảng thông tin ván đấu, thông số AI và 4 nút chức năng."""

from __future__ import annotations

from PySide6.QtCore import Signal
from PySide6.QtWidgets import QWidget

from src.controllers.contracts import BoardSnapshot


class SidebarWidget(QWidget):
    """Hiển thị thông tin ván đấu từ BoardSnapshot và phát Signal các nút bấm."""

    undo_clicked = Signal()
    hint_clicked = Signal()
    reset_clicked = Signal()
    menu_clicked = Signal()

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        # TODO [Gói 5]:
        # - Nhãn lượt hiện tại, trạng thái ván, cảnh báo "CHIẾU"
        # - Số quân mỗi bên đã bắt, trạng thái khóa/mở tâm (2,2) của từng phe
        # - Khung thông số AI: độ sâu, số nút duyệt, số lần cắt tỉa, thời gian ms
        # - Lịch sử nước đi (QListWidget / QPlainTextEdit)
        # - 4 nút: Hoàn tác (Undo), Gợi ý (Hint), Chơi lại (Reset), Về Menu

    def render(self, snapshot: BoardSnapshot) -> None:
        """Cập nhật toàn bộ nhãn, thông số AI và nút bấm theo BoardSnapshot mới."""
        # TODO [Gói 5]: vô hiệu hóa Undo/Hint khi snapshot.input_locked == True
        pass
