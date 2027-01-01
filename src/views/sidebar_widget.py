"""[GÓI 5] SidebarWidget — bảng thông tin ván đấu, thông số AI và 4 nút chức năng."""

from __future__ import annotations

from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QApplication,
    QFormLayout,
    QGridLayout,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QListWidget,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from src.controllers.contracts import BoardSnapshot
from src.core.constants import BLUE, RED
from src.views.theme import APP_QSS, BLUE_PIECE_COLOR, HIGHLIGHT_MOVE_COLOR, RED_PIECE_COLOR


class SidebarWidget(QWidget):
    """Hiển thị thông tin ván đấu từ BoardSnapshot và phát Signal các nút bấm."""

    undo_clicked = Signal()
    hint_clicked = Signal()
    reset_clicked = Signal()
    menu_clicked = Signal()

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setObjectName("sidebarRoot")
        self.setMinimumWidth(290)
        self.setMaximumWidth(350)

        root = QVBoxLayout(self)
        root.setContentsMargins(10, 10, 10, 10)
        root.setSpacing(10)

        # 1. Trạng thái & Lượt hiện tại
        status_group = QGroupBox("Trạng thái ván đấu", self)
        status_layout = QVBoxLayout(status_group)
        status_layout.setSpacing(6)

        self._lbl_status = QLabel("Sẵn sàng", status_group)
        self._lbl_status.setObjectName("statusLabel")
        self._lbl_status.setWordWrap(True)

        self._lbl_turn = QLabel("Lượt: Đỏ", status_group)
        self._lbl_turn.setObjectName("turnBadge")
        self._lbl_turn.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self._lbl_check = QLabel("", status_group)
        self._lbl_check.setObjectName("checkBanner")
        self._lbl_check.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._lbl_check.setWordWrap(True)
        self._lbl_check.hide()

        status_layout.addWidget(self._lbl_status)
        status_layout.addWidget(self._lbl_turn)
        status_layout.addWidget(self._lbl_check)
        root.addWidget(status_group)

        # 2. Quân đã bắt & Khóa tâm (2,2)
        capture_group = QGroupBox("Quân đã bắt & Tâm (2,2)", self)
        cap_grid = QGridLayout(capture_group)
        cap_grid.setHorizontalSpacing(10)
        cap_grid.setVerticalSpacing(6)

        lbl_red_hdr = QLabel("Phe Đỏ", capture_group)
        lbl_red_hdr.setStyleSheet(f"color: {RED_PIECE_COLOR}; font-weight: 700;")
        lbl_blue_hdr = QLabel("Phe Xanh", capture_group)
        lbl_blue_hdr.setStyleSheet(f"color: {BLUE_PIECE_COLOR}; font-weight: 700;")

        self._lbl_cap_red = QLabel("0 quân", capture_group)
        self._lbl_cap_blue = QLabel("0 quân", capture_group)
        self._lbl_center_red = QLabel("Tâm: Đang khóa", capture_group)
        self._lbl_center_blue = QLabel("Tâm: Đang khóa", capture_group)

        cap_grid.addWidget(lbl_red_hdr, 0, 0)
        cap_grid.addWidget(self._lbl_cap_red, 0, 1)
        cap_grid.addWidget(self._lbl_center_red, 0, 2)

        cap_grid.addWidget(lbl_blue_hdr, 1, 0)
        cap_grid.addWidget(self._lbl_cap_blue, 1, 1)
        cap_grid.addWidget(self._lbl_center_blue, 1, 2)
        root.addWidget(capture_group)

        # 3. Thông số AI
        ai_group = QGroupBox("Thông số tìm kiếm AI", self)
        ai_form = QFormLayout(ai_group)
        ai_form.setSpacing(5)

        self._lbl_depth = QLabel("—", ai_group)
        self._lbl_nodes = QLabel("—", ai_group)
        self._lbl_cutoffs = QLabel("—", ai_group)
        self._lbl_time = QLabel("—", ai_group)
        self._lbl_score = QLabel("—", ai_group)

        ai_form.addRow("Độ sâu đạt:", self._lbl_depth)
        ai_form.addRow("Số nút duyệt:", self._lbl_nodes)
        ai_form.addRow("Số lần cắt tỉa:", self._lbl_cutoffs)
        ai_form.addRow("Thời gian:", self._lbl_time)
        ai_form.addRow("Điểm đánh giá:", self._lbl_score)
        root.addWidget(ai_group)

        # 4. Lịch sử nước đi
        history_group = QGroupBox("Lịch sử nước đi", self)
        history_layout = QVBoxLayout(history_group)
        self._list_history = QListWidget(history_group)
        self._list_history.setObjectName("historyList")
        self._list_history.setAlternatingRowColors(True)
        history_layout.addWidget(self._list_history)
        root.addWidget(history_group, 1)

        # 5. Bốn nút chức năng
        btn_row_1 = QHBoxLayout()
        btn_row_1.setSpacing(8)
        self._btn_undo = QPushButton("Hoàn tác", self)
        self._btn_hint = QPushButton("Gợi ý", self)
        btn_row_1.addWidget(self._btn_undo)
        btn_row_1.addWidget(self._btn_hint)

        btn_row_2 = QHBoxLayout()
        btn_row_2.setSpacing(8)
        self._btn_reset = QPushButton("Chơi lại", self)
        self._btn_reset.setObjectName("dangerButton")
        self._btn_menu = QPushButton("Về Menu", self)
        btn_row_2.addWidget(self._btn_reset)
        btn_row_2.addWidget(self._btn_menu)

        root.addLayout(btn_row_1)
        root.addLayout(btn_row_2)

        # Kết nối Signal
        self._btn_undo.clicked.connect(self.undo_clicked.emit)
        self._btn_hint.clicked.connect(self.hint_clicked.emit)
        self._btn_reset.clicked.connect(self.reset_clicked.emit)
        self._btn_menu.clicked.connect(self.menu_clicked.emit)

    def render(self, snapshot: BoardSnapshot) -> None:
        """Cập nhật toàn bộ nhãn, thông số AI, lịch sử và nút bấm theo BoardSnapshot mới."""
        # Trạng thái & lượt
        self._lbl_status.setText(snapshot.status_text)
        if snapshot.turn == RED:
            self._lbl_turn.setText("Lượt hiện tại: ĐỎ")
            self._lbl_turn.setStyleSheet(
                f"color: {RED_PIECE_COLOR}; border-color: {RED_PIECE_COLOR};"
            )
        elif snapshot.turn == BLUE:
            self._lbl_turn.setText("Lượt hiện tại: XANH")
            self._lbl_turn.setStyleSheet(
                f"color: {BLUE_PIECE_COLOR}; border-color: {BLUE_PIECE_COLOR};"
            )
        else:
            self._lbl_turn.setText("Lượt hiện tại: —")
            self._lbl_turn.setStyleSheet("")

        # Cảnh báo CHIẾU
        if snapshot.in_check_side is not None:
            side_name = "ĐỎ" if snapshot.in_check_side == RED else "XANH"
            self._lbl_check.setText(f"CHIẾU! Tướng {side_name} đang bị đe dọa")
            self._lbl_check.show()
        else:
            self._lbl_check.hide()

        # Quân đã bắt & trạng thái mở tâm
        self._lbl_cap_red.setText(f"{snapshot.captured_red} quân")
        self._lbl_cap_blue.setText(f"{snapshot.captured_blue} quân")
        self._set_center_label(self._lbl_center_red, snapshot.center_open_red)
        self._set_center_label(self._lbl_center_blue, snapshot.center_open_blue)

        # Thông số AI
        stats = snapshot.ai_stats
        if stats is None:
            self._lbl_depth.setText("—")
            self._lbl_nodes.setText("—")
            self._lbl_cutoffs.setText("—")
            self._lbl_time.setText("—")
            self._lbl_score.setText("—")
        else:
            self._lbl_depth.setText(str(stats.depth_reached))
            self._lbl_nodes.setText(f"{stats.nodes:,}")
            self._lbl_cutoffs.setText(f"{stats.cutoffs:,}")
            self._lbl_time.setText(f"{stats.time_ms:.1f} ms")
            self._lbl_score.setText(f"{stats.score:+.1f}")

        # Lịch sử nước đi (tự cuộn xuống cuối)
        self._list_history.clear()
        for step, move_text in enumerate(snapshot.move_history_text, start=1):
            self._list_history.addItem(f"{step:>2}. {move_text}")
        if self._list_history.count() > 0:
            self._list_history.scrollToBottom()

        # Vô hiệu hóa Undo & Hint khi input_locked == True
        allow_actions = not snapshot.input_locked
        self._btn_undo.setEnabled(allow_actions)
        self._btn_hint.setEnabled(allow_actions)

    @staticmethod
    def _set_center_label(label: QLabel, is_open: bool) -> None:
        if is_open:
            label.setText("Tâm: Đã mở")
            label.setStyleSheet(f"color: {HIGHLIGHT_MOVE_COLOR}; font-weight: 600;")
        else:
            label.setText("Tâm: Khóa")
            label.setStyleSheet("color: #B45309; font-weight: 600;")


if __name__ == "__main__":
    import sys
    from types import SimpleNamespace

    app = QApplication(sys.argv)
    app.setStyleSheet(APP_QSS)

    fake_stats = SimpleNamespace(
        depth_reached=5,
        nodes=12480,
        cutoffs=3920,
        time_ms=412.6,
        score=145.0,
    )
    fake_snapshot = BoardSnapshot(
        board=(0,) * 25,
        turn=BLUE,
        captured_red=2,
        captured_blue=0,
        center_open_red=True,
        center_open_blue=False,
        in_check_side=BLUE,
        status_text="Đang chơi (Bản 1 — PvE Khó)",
        move_history_text=(
            "Đỏ: (0,2)→(2,0) [ăn]",
            "Xanh: (4,2)→(3,2)",
            "Đỏ: (1,1)→(2,2)",
            "Xanh: (3,1)→(2,1)",
        ),
        ai_stats=fake_stats,
        input_locked=False,
    )

    sidebar = SidebarWidget()
    sidebar.setWindowTitle("Xem thử SidebarWidget — Gói 5 Đợt 1")
    sidebar.resize(330, 620)
    sidebar.undo_clicked.connect(lambda: print("undo_clicked"))
    sidebar.hint_clicked.connect(lambda: print("hint_clicked"))
    sidebar.reset_clicked.connect(lambda: print("reset_clicked"))
    sidebar.menu_clicked.connect(lambda: print("menu_clicked"))
    sidebar.render(fake_snapshot)
    sidebar.show()
    sys.exit(app.exec())
