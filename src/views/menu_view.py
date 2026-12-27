"""[GÓI 5] MenuView — màn hình chọn chế độ chơi (PvP/PvE, Bản 1/2, phe, độ khó)."""

from __future__ import annotations

from PySide6.QtCore import Signal
from PySide6.QtWidgets import QWidget

from src.controllers.contracts import GameConfig


class MenuView(QWidget):
    """View màn hình chính, chỉ phát Signal về AppController."""

    start_requested = Signal(object)  # phát GameConfig
    rules_requested = Signal()

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        # TODO [Gói 5]:
        # - Radio/ComboBox chọn: Chế độ (PvP / PvE), Phiên bản (1 / 2), Phe cầm (Đỏ / Xanh), Độ khó (Dễ / TB / Khó)
        # - Nút "Bắt đầu" -> emit start_requested(GameConfig(...))
        # - Nút "Xem luật" -> emit rules_requested()
