"""[GÓI 4] GameController — điều phối một ván cờ (giữ GameState, gọi rules/AI, cập nhật View)."""

from __future__ import annotations

from PySide6.QtCore import QObject, Signal, Slot

from src.controllers.contracts import GameConfig


class GameController(QObject):
    """Quản lý luồng ván đấu PvP/PvE, đặt 2 Tướng Bản 2, Undo/Hint/Reset và QThread AI."""

    back_to_menu_requested = Signal()

    def __init__(self, main_window: object, board_widget: object, sidebar_widget: object) -> None:
        super().__init__()
        self.main_window = main_window
        self.board_widget = board_widget
        self.sidebar_widget = sidebar_widget
        # TODO [Gói 4]: nối các Signal của board_widget & sidebar_widget vào các Slot bên dưới

    def start_game(self, config: GameConfig) -> None:
        """Khởi tạo ván mới theo cấu hình Menu (bật setup_mode nếu Bản 2 người chọn slot)."""
        # TODO [Gói 4]
        raise NotImplementedError("TODO [Gói 4]: cài đặt GameController.start_game")

    @Slot(int)
    def on_cell_clicked(self, cell_idx: int) -> None:
        """Xử lý click ô cờ (chọn slot Bản 2 / chọn quân / thực hiện nước đi)."""
        # TODO [Gói 4]
        raise NotImplementedError("TODO [Gói 4]: cài đặt GameController.on_cell_clicked")

    @Slot()
    def on_undo_clicked(self) -> None:
        """Hoàn tác nước đi (PvP lùi 1 nửa lượt, PvE lùi 2 nửa lượt)."""
        # TODO [Gói 4]
        raise NotImplementedError("TODO [Gói 4]: cài đặt GameController.on_undo_clicked")

    @Slot()
    def on_hint_clicked(self) -> None:
        """Gợi ý nước đi tốt nhất bằng AI mức Khó (không sửa trạng thái ván)."""
        # TODO [Gói 4]
        raise NotImplementedError("TODO [Gói 4]: cài đặt GameController.on_hint_clicked")

    @Slot()
    def on_reset_clicked(self) -> None:
        """Chơi lại ván mới với cấu hình hiện tại."""
        # TODO [Gói 4]
        raise NotImplementedError("TODO [Gói 4]: cài đặt GameController.on_reset_clicked")
