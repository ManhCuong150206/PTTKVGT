"""[GÓI 4] AppController — điều phối chuyển màn hình Menu <-> Play và mở hộp thoại luật chơi."""

from __future__ import annotations

from PySide6.QtCore import QObject, Slot

from src.controllers.contracts import GameConfig


class AppController(QObject):
    """Lớp điều phối cấp ứng dụng trong kiến trúc MVC."""

    def __init__(self, main_window: object, menu_view: object, game_controller: object) -> None:
        super().__init__()
        self.main_window = main_window
        self.menu_view = menu_view
        self.game_controller = game_controller
        # TODO [Gói 4]:
        # - nối menu_view.start_requested -> self.on_start_requested
        # - nối menu_view.rules_requested -> self.on_rules_requested
        # - nối game_controller.back_to_menu_requested -> self.on_back_to_menu

    @Slot(object)
    def on_start_requested(self, config: GameConfig) -> None:
        """Nhận cấu hình từ Menu, khởi động ván đấu và chuyển sang màn hình Play."""
        # TODO [Gói 4]
        raise NotImplementedError("TODO [Gói 4]: cài đặt AppController.on_start_requested")

    @Slot()
    def on_rules_requested(self) -> None:
        """Hiển thị tóm tắt luật chơi từ docs/RULES.md."""
        # TODO [Gói 4]
        raise NotImplementedError("TODO [Gói 4]: cài đặt AppController.on_rules_requested")

    @Slot()
    def on_back_to_menu(self) -> None:
        """Dừng AI nếu đang chạy và quay về màn hình Menu."""
        # TODO [Gói 4]
        raise NotImplementedError("TODO [Gói 4]: cài đặt AppController.on_back_to_menu")
