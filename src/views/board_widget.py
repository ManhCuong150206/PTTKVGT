"""[GÓI 4] BoardWidget — vẽ bàn cờ 5x5 bằng QPainter và phát Signal cell_clicked(int)."""

from __future__ import annotations

from PySide6.QtCore import Signal
from PySide6.QtWidgets import QWidget

from src.controllers.contracts import BoardSnapshot


class BoardWidget(QWidget):
    """View bàn cờ thuần hiển thị: chỉ vẽ từ BoardSnapshot và phát Signal khi click."""

    cell_clicked = Signal(int)  # chỉ số 0..24

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self._snapshot: BoardSnapshot | None = None
        self.setMinimumSize(460, 460)
        # TODO [Gói 4]: hỗ trợ vẽ lưới 5x5, đường chéo (r+c chẵn), quân Tướng/Quân,
        # ổ khóa tâm (12), chấm xanh legal_targets, viền đỏ capture_targets,
        # nước vừa đi last_move, gợi ý hint_move, và 3 ô '?' khi setup_mode == True.

    def render(self, snapshot: BoardSnapshot) -> None:
        """Nhận bản chụp mới từ Controller và yêu cầu Qt vẽ lại."""
        self._snapshot = snapshot
        self.update()
