"""[GÓI 1] Biểu diễn nước đi, bản ghi hoàn tác và trạng thái ván cờ GameState.

Quy tắc:
- make_move / undo_move sửa tại chỗ (O(1)), TUYỆT ĐỐI không dùng copy.deepcopy.
- clone() CHỈ dùng khi gửi bản sao trạng thái sang QThread cho AI.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from src.core.board import ZOBRIST_CENTER_OPEN, ZOBRIST_PIECE, ZOBRIST_TURN
from src.core.constants import (
    BLUE,
    BLUE_GENERAL,
    BLUE_SOLDIER,
    EMPTY,
    N_POINTS,
    RED,
    RED_GENERAL,
    RED_SOLDIER,
    V1_BLUE_GENERAL,
    V1_BLUE_SOLDIERS,
    V1_RED_GENERAL,
    V1_RED_SOLDIERS,
    V2_BLUE_GENERAL,
    V2_BLUE_SOLDIERS,
    V2_GENERAL_SLOTS,
    enemy,
)


@dataclass(slots=True, frozen=True)
class Move:
    """Biểu diễn một nước đi từ src tới dst."""

    src: int
    dst: int
    is_capture: bool = False
    captured_piece: int = EMPTY


@dataclass(slots=True)
class UndoRecord:
    """Bản ghi tối thiểu để hoàn tác một nước đi trong O(1)."""

    move: Move
    moved_piece: int
    prev_halfmove: int
    prev_zobrist: int


def compute_zobrist(board: list[int], turn: int, captured: dict[int, int]) -> int:
    """Tính lại khóa Zobrist 64-bit đầy đủ từ bàn cờ, lượt đi và trạng thái mở tâm."""
    h = 0
    for u, piece in enumerate(board):
        if piece != EMPTY:
            h ^= ZOBRIST_PIECE[u][piece + 2]
    if turn == BLUE:
        h ^= ZOBRIST_TURN
    if captured[RED] >= 1:
        h ^= ZOBRIST_CENTER_OPEN[RED]
    if captured[BLUE] >= 1:
        h ^= ZOBRIST_CENTER_OPEN[BLUE]
    return h


@dataclass(slots=True)
class GameState:
    """Trạng thái đầy đủ của một ván Cờ Tướng Quân."""

    board: list[int] = field(default_factory=lambda: [EMPTY] * N_POINTS)
    turn: int = RED
    captured: dict[int, int] = field(default_factory=lambda: {RED: 0, BLUE: 0})
    version: int = 1
    halfmove_clock: int = 0
    zobrist: int = 0
    position_counts: dict[int, int] = field(default_factory=dict)
    history: list[UndoRecord] = field(default_factory=list)

    def make_move(self, move: Move) -> UndoRecord:
        """Thực hiện nước đi tại chỗ và trả về UndoRecord để hoàn tác."""
        side = self.turn
        moved_piece = self.board[move.src]
        if moved_piece == EMPTY:
            raise ValueError(f"Cannot move from empty square {move.src}")

        record = UndoRecord(
            move=move,
            moved_piece=moved_piece,
            prev_halfmove=self.halfmove_clock,
            prev_zobrist=self.zobrist,
        )

        z = self.zobrist ^ ZOBRIST_PIECE[move.src][moved_piece + 2]
        if move.is_capture:
            cap_piece = self.board[move.dst]
            if cap_piece == EMPTY:
                raise ValueError(f"Capture move targets empty square {move.dst}")
            z ^= ZOBRIST_PIECE[move.dst][cap_piece + 2]
            if self.captured[side] == 0:
                z ^= ZOBRIST_CENTER_OPEN[side]
            self.captured[side] += 1
            self.halfmove_clock = 0
        else:
            self.halfmove_clock += 1

        z ^= ZOBRIST_PIECE[move.dst][moved_piece + 2]
        self.board[move.src] = EMPTY
        self.board[move.dst] = moved_piece

        self.turn = enemy(side)
        z ^= ZOBRIST_TURN
        self.zobrist = z

        self.position_counts[z] = self.position_counts.get(z, 0) + 1
        self.history.append(record)
        return record

    def undo_move(self, record: UndoRecord) -> None:
        """Hoàn tác nước đi tại chỗ, khôi phục trạng thái giống hệt trước make_move."""
        cnt = self.position_counts.get(self.zobrist, 0)
        if cnt <= 1:
            self.position_counts.pop(self.zobrist, None)
        else:
            self.position_counts[self.zobrist] = cnt - 1

        self.turn = enemy(self.turn)
        side = self.turn
        move = record.move

        self.board[move.src] = record.moved_piece
        if move.is_capture:
            self.board[move.dst] = move.captured_piece
            self.captured[side] -= 1
        else:
            self.board[move.dst] = EMPTY

        self.halfmove_clock = record.prev_halfmove
        self.zobrist = record.prev_zobrist

        if self.history and self.history[-1] is record:
            self.history.pop()
        elif self.history and self.history[-1] == record:
            self.history.pop()

    def clone(self) -> GameState:
        """Tạo bản sao độc lập (CHỈ dùng khi gửi sang QThread hoặc benchmark)."""
        return GameState(
            board=self.board.copy(),
            turn=self.turn,
            captured=self.captured.copy(),
            version=self.version,
            halfmove_clock=self.halfmove_clock,
            zobrist=self.zobrist,
            position_counts=self.position_counts.copy(),
            history=self.history.copy(),
        )


def new_game(
    version: int = 1,
    red_general_slots: tuple[int, int] | None = None,
) -> GameState:
    """Khởi tạo ván cờ mới đúng tọa độ Phiên bản 1 hoặc Phiên bản 2 (docs/RULES.md)."""
    board = [EMPTY] * N_POINTS

    if version == 1:
        board[V1_RED_GENERAL] = RED_GENERAL
        for u in V1_RED_SOLDIERS:
            board[u] = RED_SOLDIER
        board[V1_BLUE_GENERAL] = BLUE_GENERAL
        for u in V1_BLUE_SOLDIERS:
            board[u] = BLUE_SOLDIER
    elif version == 2:
        if red_general_slots is None or len(red_general_slots) != 2:
            raise ValueError("Phiên bản 2 cần đúng 2 ô trong V2_GENERAL_SLOTS cho 2 Tướng Đỏ.")
        s1, s2 = red_general_slots
        if s1 == s2 or s1 not in V2_GENERAL_SLOTS or s2 not in V2_GENERAL_SLOTS:
            raise ValueError(f"Cặp ô Tướng Đỏ không hợp lệ: {red_general_slots}")
        board[s1] = RED_GENERAL
        board[s2] = RED_GENERAL
        board[V2_BLUE_GENERAL] = BLUE_GENERAL
        for u in V2_BLUE_SOLDIERS:
            board[u] = BLUE_SOLDIER
    else:
        raise ValueError(f"Phiên bản không hợp lệ: {version}")

    captured = {RED: 0, BLUE: 0}
    z = compute_zobrist(board, RED, captured)
    return GameState(
        board=board,
        turn=RED,
        captured=captured,
        version=version,
        halfmove_clock=0,
        zobrist=z,
        position_counts={z: 1},
        history=[],
    )
