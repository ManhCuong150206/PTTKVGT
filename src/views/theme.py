"""[GÓI 5] Bảng màu, font chữ và QSS stylesheet dùng chung toàn ứng dụng PySide6."""

# TODO [Gói 5]: hoàn thiện bảng màu hài hòa & stylesheet hiện đại cho QPushButton, QLabel, QGroupBox...
PRIMARY_COLOR = "#1B365D"
RED_PIECE_COLOR = "#C62828"
BLUE_PIECE_COLOR = "#1565C0"
BOARD_BG_COLOR = "#F5E6C8"
BOARD_LINE_COLOR = "#4E342E"
HIGHLIGHT_MOVE_COLOR = "#2E7D32"
HIGHLIGHT_CAPTURE_COLOR = "#D32F2F"
LOCKED_CENTER_COLOR = "#F9A825"

APP_QSS = """
QWidget {
    font-family: "Segoe UI", Arial, sans-serif;
    font-size: 13px;
}
"""
