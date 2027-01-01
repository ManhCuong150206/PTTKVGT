"""[GÓI 5] Bảng màu, font chữ và QSS stylesheet dùng chung toàn ứng dụng PySide6."""

from __future__ import annotations

PRIMARY_COLOR = "#1B365D"
PRIMARY_HOVER_COLOR = "#25497E"
PRIMARY_PRESSED_COLOR = "#122540"
RED_PIECE_COLOR = "#C62828"
BLUE_PIECE_COLOR = "#1565C0"
BOARD_BG_COLOR = "#F5E6C8"
BOARD_LINE_COLOR = "#4E342E"
HIGHLIGHT_MOVE_COLOR = "#2E7D32"
HIGHLIGHT_CAPTURE_COLOR = "#D32F2F"
LOCKED_CENTER_COLOR = "#F9A825"

APP_BG_COLOR = "#F4F6F9"
SURFACE_COLOR = "#FFFFFF"
BORDER_COLOR = "#D5DCE6"
TEXT_COLOR = "#1E293B"
MUTED_TEXT_COLOR = "#64748B"
CHECK_BG_COLOR = "#FEE2E2"
CHECK_BORDER_COLOR = "#DC2626"
CHECK_TEXT_COLOR = "#991B1B"

APP_QSS = f"""
QWidget {{
    font-family: "Segoe UI", Arial, sans-serif;
    font-size: 13px;
    color: {TEXT_COLOR};
}}

QMainWindow, QWidget#menuRoot, QWidget#sidebarRoot {{
    background-color: {APP_BG_COLOR};
}}

QFrame#menuCard {{
    background-color: {SURFACE_COLOR};
    border: 1px solid {BORDER_COLOR};
    border-radius: 12px;
}}

QLabel#titleLabel {{
    font-size: 26px;
    font-weight: 700;
    color: {PRIMARY_COLOR};
    letter-spacing: 0.5px;
}}

QLabel#subtitleLabel {{
    font-size: 13px;
    color: {MUTED_TEXT_COLOR};
}}

QLabel#statusLabel {{
    font-size: 13px;
    font-weight: 600;
    color: {PRIMARY_COLOR};
}}

QLabel#turnBadge {{
    font-size: 13px;
    font-weight: 700;
    padding: 5px 10px;
    border-radius: 6px;
    border: 1px solid {BORDER_COLOR};
    background-color: {SURFACE_COLOR};
}}

QLabel#checkBanner {{
    background-color: {CHECK_BG_COLOR};
    color: {CHECK_TEXT_COLOR};
    border: 1.5px solid {CHECK_BORDER_COLOR};
    border-radius: 6px;
    padding: 6px 10px;
    font-weight: 700;
    font-size: 13px;
}}

QLabel#mutedLabel {{
    color: {MUTED_TEXT_COLOR};
    font-size: 12px;
}}

QGroupBox {{
    background-color: {SURFACE_COLOR};
    border: 1px solid {BORDER_COLOR};
    border-radius: 8px;
    margin-top: 12px;
    padding: 12px 10px 10px 10px;
    font-weight: 600;
    color: {PRIMARY_COLOR};
}}

QGroupBox::title {{
    subcontrol-origin: margin;
    subcontrol-position: top left;
    left: 10px;
    padding: 0 5px;
    background-color: {SURFACE_COLOR};
}}

QGroupBox:disabled {{
    color: {MUTED_TEXT_COLOR};
    background-color: #F8FAFC;
}}

QRadioButton {{
    spacing: 8px;
    padding: 3px 0;
    font-weight: 400;
    color: {TEXT_COLOR};
}}

QRadioButton:disabled {{
    color: {MUTED_TEXT_COLOR};
}}

QComboBox {{
    background-color: {SURFACE_COLOR};
    border: 1px solid {BORDER_COLOR};
    border-radius: 6px;
    padding: 6px 10px;
    min-height: 20px;
}}

QComboBox:hover:enabled {{
    border-color: {PRIMARY_COLOR};
}}

QComboBox:disabled {{
    background-color: #F1F5F9;
    color: {MUTED_TEXT_COLOR};
}}

QPushButton {{
    background-color: {SURFACE_COLOR};
    color: {TEXT_COLOR};
    border: 1px solid {BORDER_COLOR};
    border-radius: 6px;
    padding: 8px 14px;
    font-weight: 600;
}}

QPushButton:hover:enabled {{
    background-color: #EBF0F7;
    border-color: {PRIMARY_COLOR};
}}

QPushButton:pressed:enabled {{
    background-color: #DCE5F2;
}}

QPushButton:disabled {{
    background-color: #F1F5F9;
    color: #94A3B8;
    border-color: #E2E8F0;
}}

QPushButton#primaryButton {{
    background-color: {PRIMARY_COLOR};
    color: #FFFFFF;
    border: 1px solid {PRIMARY_COLOR};
    font-size: 14px;
    padding: 10px 18px;
}}

QPushButton#primaryButton:hover:enabled {{
    background-color: {PRIMARY_HOVER_COLOR};
    border-color: {PRIMARY_HOVER_COLOR};
}}

QPushButton#primaryButton:pressed:enabled {{
    background-color: {PRIMARY_PRESSED_COLOR};
}}

QPushButton#dangerButton {{
    color: {HIGHLIGHT_CAPTURE_COLOR};
    border-color: #F1C4C4;
}}

QPushButton#dangerButton:hover:enabled {{
    background-color: #FDECEC;
    border-color: {HIGHLIGHT_CAPTURE_COLOR};
}}

QListWidget#historyList {{
    background-color: {SURFACE_COLOR};
    border: 1px solid {BORDER_COLOR};
    border-radius: 6px;
    padding: 4px;
    font-family: "Consolas", "Courier New", monospace;
    font-size: 12px;
}}

QListWidget#historyList::item {{
    padding: 3px 6px;
    border-radius: 3px;
}}

QListWidget#historyList::item:alternate {{
    background-color: #F8FAFC;
}}
"""
