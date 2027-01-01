"""[GÓI 5] MenuView — màn hình chọn chế độ chơi (PvP/PvE, Bản 1/2, phe, độ khó)."""

from __future__ import annotations

from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QApplication,
    QButtonGroup,
    QComboBox,
    QFormLayout,
    QFrame,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QRadioButton,
    QVBoxLayout,
    QWidget,
)

from src.controllers.contracts import GameConfig
from src.core.constants import BLUE, RED
from src.views.theme import APP_QSS


class MenuView(QWidget):
    """View màn hình chính, chỉ phát Signal về AppController."""

    start_requested = Signal(object)  # phát GameConfig
    rules_requested = Signal()

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setObjectName("menuRoot")

        outer_layout = QVBoxLayout(self)
        outer_layout.setContentsMargins(32, 32, 32, 32)
        outer_layout.addStretch(1)

        card = QFrame(self)
        card.setObjectName("menuCard")
        card.setMaximumWidth(520)
        card.setMinimumWidth(420)
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(28, 28, 28, 24)
        card_layout.setSpacing(14)

        # Tiêu đề
        title = QLabel("CỜ TƯỚNG QUÂN", card)
        title.setObjectName("titleLabel")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        subtitle = QLabel("Nhóm 1 · Python + PySide6 · Kiến trúc MVC", card)
        subtitle.setObjectName("subtitleLabel")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)

        card_layout.addWidget(title)
        card_layout.addWidget(subtitle)

        # 1. Chọn chế độ chơi
        mode_group = QGroupBox("Chế độ chơi", card)
        mode_layout = QHBoxLayout(mode_group)
        self._rb_pvp = QRadioButton("Người vs Người (PvP)", mode_group)
        self._rb_pve = QRadioButton("Người vs Máy (PvE)", mode_group)
        self._rb_pve.setChecked(True)

        self._mode_btn_group = QButtonGroup(self)
        self._mode_btn_group.addButton(self._rb_pvp)
        self._mode_btn_group.addButton(self._rb_pve)
        mode_layout.addWidget(self._rb_pvp)
        mode_layout.addWidget(self._rb_pve)
        card_layout.addWidget(mode_group)

        # 2. Chọn phiên bản bàn cờ
        version_group = QGroupBox("Phiên bản luật", card)
        version_layout = QVBoxLayout(version_group)
        self._rb_v1 = QRadioButton("Bản 1 — Mỗi bên 1 Tướng và 9 Quân", version_group)
        self._rb_v2 = QRadioButton(
            "Bản 2 — Đỏ 2 Tướng (chọn 2/3 ô ?), Xanh 1 Tướng và 9 Quân",
            version_group,
        )
        self._rb_v1.setChecked(True)

        self._version_btn_group = QButtonGroup(self)
        self._version_btn_group.addButton(self._rb_v1)
        self._version_btn_group.addButton(self._rb_v2)
        version_layout.addWidget(self._rb_v1)
        version_layout.addWidget(self._rb_v2)
        card_layout.addWidget(version_group)

        # 3. Cấu hình AI (tự khóa khi chọn PvP)
        self._ai_group = QGroupBox("Cấu hình đấu với Máy (AI)", card)
        ai_form = QFormLayout(self._ai_group)
        ai_form.setSpacing(10)

        self._cmb_side = QComboBox(self._ai_group)
        self._cmb_side.addItem("Đỏ (đi trước)", RED)
        self._cmb_side.addItem("Xanh (đi sau)", BLUE)

        self._cmb_level = QComboBox(self._ai_group)
        self._cmb_level.addItem("Dễ (Tham lam D = 1)", "easy")
        self._cmb_level.addItem("Trung bình (Alpha-Beta D = 3)", "medium")
        self._cmb_level.addItem("Khó (Alpha-Beta + Move Ordering)", "hard")
        self._cmb_level.setCurrentIndex(1)

        ai_form.addRow("Phe người chơi:", self._cmb_side)
        ai_form.addRow("Độ khó AI:", self._cmb_level)
        card_layout.addWidget(self._ai_group)

        # 4. Nút hành động
        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(12)

        self._btn_rules = QPushButton("Xem luật", card)
        self._btn_start = QPushButton("Bắt đầu", card)
        self._btn_start.setObjectName("primaryButton")

        btn_layout.addWidget(self._btn_rules, 1)
        btn_layout.addWidget(self._btn_start, 2)
        card_layout.addSpacing(4)
        card_layout.addLayout(btn_layout)

        center_row = QHBoxLayout()
        center_row.addStretch(1)
        center_row.addWidget(card)
        center_row.addStretch(1)
        outer_layout.addLayout(center_row)
        outer_layout.addStretch(1)

        # Kết nối tín hiệu nội bộ
        self._rb_pvp.toggled.connect(self._update_ai_group_enabled)
        self._rb_pve.toggled.connect(self._update_ai_group_enabled)
        self._btn_start.clicked.connect(self._on_start_clicked)
        self._btn_rules.clicked.connect(self.rules_requested.emit)

        self._update_ai_group_enabled()

    def _update_ai_group_enabled(self) -> None:
        self._ai_group.setEnabled(self._rb_pve.isChecked())

    def current_config(self) -> GameConfig:
        """Tạo GameConfig từ các lựa chọn hiện tại trên giao diện."""
        mode = "pve" if self._rb_pve.isChecked() else "pvp"
        version = 1 if self._rb_v1.isChecked() else 2
        human_side = int(self._cmb_side.currentData())
        level = str(self._cmb_level.currentData())
        return GameConfig(
            mode=mode,
            version=version,
            human_side=human_side,
            level=level,
            red_general_slots=None,
        )

    def _on_start_clicked(self) -> None:
        self.start_requested.emit(self.current_config())


if __name__ == "__main__":
    import sys

    app = QApplication(sys.argv)
    app.setStyleSheet(APP_QSS)
    view = MenuView()
    view.setWindowTitle("Xem thử MenuView — Gói 5 Đợt 1")
    view.resize(760, 580)
    view.start_requested.connect(lambda cfg: print("start_requested:", cfg))
    view.rules_requested.connect(lambda: print("rules_requested"))
    view.show()
    sys.exit(app.exec())
