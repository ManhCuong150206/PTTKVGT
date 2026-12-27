"""Hợp đồng dữ liệu dùng chung giữa Controller và View (Leader khóa sẵn).

Nhờ `GameConfig` và `BoardSnapshot`:
- View (Gói 5: MenuView, SidebarWidget; Gói 4: BoardWidget) KHÔNG cần import `GameState`, `rules` hay `ai`.
- Hai gói UI có thể code và tự test độc lập bằng dữ liệu giả.
"""

from __future__ import annotations

from dataclasses import dataclass

from src.ai.base import SearchStats
from src.core.constants import RED


@dataclass(slots=True, frozen=True)
class GameConfig:
    """Cấu hình người dùng chọn ở màn hình Menu."""

    mode: str = "pvp"  # "pvp" | "pve"
    version: int = 1  # 1 | 2
    human_side: int = RED  # RED | BLUE (chỉ dùng khi mode == "pve")
    level: str = "medium"  # "easy" | "medium" | "hard"
    red_general_slots: tuple[int, int] | None = None


@dataclass(slots=True, frozen=True)
class BoardSnapshot:
    """Bản chụp trạng thái chỉ-đọc mà Controller gửi cho View để vẽ lại."""

    board: tuple[int, ...]
    turn: int = RED
    captured_red: int = 0
    captured_blue: int = 0
    center_open_red: bool = False
    center_open_blue: bool = False
    selected_cell: int | None = None
    legal_targets: tuple[int, ...] = ()
    capture_targets: tuple[int, ...] = ()
    last_move: tuple[int, int] | None = None
    hint_move: tuple[int, int] | None = None
    in_check_side: int | None = None
    status_text: str = "Sẵn sàng"
    move_history_text: tuple[str, ...] = ()
    ai_stats: SearchStats | None = None
    setup_mode: bool = False
    chosen_slots: tuple[int, ...] = ()
    input_locked: bool = False
