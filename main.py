"""[GÓI 4] Composition Root: khởi tạo Model + View + Controller và chạy QApplication."""

from __future__ import annotations

import sys

from PySide6.QtWidgets import QApplication, QHBoxLayout, QWidget

from src.controllers.app_controller import AppController
from src.controllers.game_controller import GameController
from src.views.board_widget import BoardWidget
from src.views.main_window import MainWindow
from src.views.menu_view import MenuView
from src.views.sidebar_widget import SidebarWidget
from src.views.theme import APP_QSS


def main() -> None:
    """Điểm khởi chạy ứng dụng Cờ Tướng Quân (MVC)."""
    app = QApplication(sys.argv)
    app.setStyleSheet(APP_QSS)

    menu_view = MenuView()
    board_widget = BoardWidget()
    sidebar_widget = SidebarWidget()

    play_view = QWidget()
    layout = QHBoxLayout(play_view)
    layout.addWidget(board_widget, stretch=3)
    layout.addWidget(sidebar_widget, stretch=1)

    window = MainWindow(menu_view=menu_view, play_view=play_view)
    game_controller = GameController(window, board_widget, sidebar_widget)
    _app_controller = AppController(window, menu_view, game_controller)

    window.show_screen("menu")
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
