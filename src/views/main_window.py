"""[GÓI 4] MainWindow — khung mỏng QStackedWidget chuyển Menu <-> Play (KHÔNG chứa logic game)."""

from __future__ import annotations

from PySide6.QtWidgets import QMainWindow, QMessageBox, QStackedWidget, QWidget


class MainWindow(QMainWindow):
    """Cửa sổ chính của ứng dụng Cờ Tướng Quân."""

    def __init__(self, menu_view: QWidget, play_view: QWidget) -> None:
        super().__init__()
        self.setWindowTitle("Cờ Tướng Quân — Nhóm 1 (Python + PySide6 · MVC)")
        self.resize(980, 680)
        self._stack = QStackedWidget(self)
        self._stack.addWidget(menu_view)
        self._stack.addWidget(play_view)
        self._screens: dict[str, QWidget] = {"menu": menu_view, "play": play_view}
        self.setCentralWidget(self._stack)

    def show_screen(self, name: str) -> None:
        """Chuyển màn hình theo tên: 'menu' hoặc 'play'."""
        widget = self._screens.get(name)
        if widget is not None:
            self._stack.setCurrentWidget(widget)

    def show_result_dialog(self, title: str, message: str) -> None:
        """Hiển thị hộp thoại thông báo kết quả ván đấu hoặc luật chơi."""
        QMessageBox.information(self, title, message)
