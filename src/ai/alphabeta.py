"""[GÓI 3] Thuật toán Alpha-Beta cơ bản & Alpha-Beta + Move Ordering (+ Iterative Deepening)."""

from __future__ import annotations

from dataclasses import dataclass
import math
import time

from src.ai.base import BaseAI, SearchStats
from src.ai.evaluator import evaluate
from src.core.constants import WIN_SCORE, CENTER, DEGREE_8_POINTS, GENERAL
from src.core.rules import check_terminal, generate_legal_moves
from src.core.state import GameState, Move


class _SearchTimeout(Exception):
    """Ngoại lệ nội bộ báo hết thời gian tìm kiếm trong Iterative Deepening."""


@dataclass
class _SearchContext:
    """Bộ đếm thống kê và mốc thời gian dùng chung trong một lượt tìm kiếm."""

    nodes: int = 0
    cutoffs: int = 0
    deadline: float | None = None


def order_moves(state: GameState, moves: list[Move]) -> list[Move]:
    """Sắp xếp thứ tự nước đi: Ăn Tướng > Ăn Quân > Vào tâm > Đỉnh bậc 8 > Thường."""

    def _priority(move: Move) -> int:
        if move.is_capture:
            if abs(state.board[move.dst]) == GENERAL:
                return 10000
            return 1000
        if move.dst == CENTER:
            return 200
        if move.dst in DEGREE_8_POINTS:
            return 100
        return 0

    return sorted(moves, key=_priority, reverse=True)


def _terminal_score(status: object, root_side: int, depth: int) -> float | None:
    """Quy đổi kết quả check_terminal sang điểm số; trả None nếu ván chưa kết thúc.

    TODO: Đối chiếu giá trị trả về thực tế của check_terminal trong src/core/rules.py
    và sửa lại 4 nhánh so sánh bên dưới nếu tên trạng thái khác.
    """
    value = getattr(status, "name", status)
    if value == "ONGOING":
        return None
    if value == "DRAW":
        return 0.0
    if (value == "RED_WIN" and root_side > 0) or (value == "BLUE_WIN" and root_side < 0):
        return float(WIN_SCORE + depth)
    if (value == "BLUE_WIN" and root_side > 0) or (value == "RED_WIN" and root_side < 0):
        return float(-(WIN_SCORE + depth))
    raise ValueError(f"Trạng thái check_terminal không hợp lệ: {status!r}")


def _alphabeta(
    state: GameState,
    depth: int,
    alpha: float,
    beta: float,
    maximizing: bool,
    root_side: int,
    ctx: _SearchContext,
    use_ordering: bool,
) -> float:
    """Đệ quy Minimax kết hợp cắt tỉa Alpha-Beta."""
    if ctx.deadline is not None and time.perf_counter() >= ctx.deadline:
        raise _SearchTimeout()

    ctx.nodes += 1
    legal_moves = generate_legal_moves(state)
    status = check_terminal(state, legal_moves)
    term_score = _terminal_score(status, root_side, depth)
    if term_score is not None:
        return term_score

    if depth == 0:
        return evaluate(state, root_side)

    moves = order_moves(state, legal_moves) if use_ordering else legal_moves

    if maximizing:
        value = -math.inf
        for move in moves:
            record = state.make_move(move)
            try:
                score = _alphabeta(
                    state,
                    depth - 1,
                    alpha,
                    beta,
                    False,
                    root_side,
                    ctx,
                    use_ordering,
                )
            finally:
                state.undo_move(record)

            if score > value:
                value = score
            if value > alpha:
                alpha = value
            if alpha >= beta:
                ctx.cutoffs += 1
                break
        return value

    value = math.inf
    for move in moves:
        record = state.make_move(move)
        try:
            score = _alphabeta(
                state,
                depth - 1,
                alpha,
                beta,
                True,
                root_side,
                ctx,
                use_ordering,
            )
        finally:
            state.undo_move(record)

        if score < value:
            value = score
        if value < beta:
            beta = value
        if alpha >= beta:
            ctx.cutoffs += 1
            break
    return value


def _search_root(
    state: GameState,
    moves: list[Move],
    depth: int,
    root_side: int,
    ctx: _SearchContext,
    use_ordering: bool,
) -> tuple[Move, float]:
    """Duyệt nút gốc cho một độ sâu cố định; ném _SearchTimeout nếu quá deadline."""
    if ctx.deadline is not None and time.perf_counter() >= ctx.deadline:
        raise _SearchTimeout()

    ctx.nodes += 1
    alpha = -math.inf
    beta = math.inf
    best_score = -math.inf
    best_move = moves[0]

    for move in moves:
        record = state.make_move(move)
        try:
            score = _alphabeta(
                state,
                depth - 1,
                alpha,
                beta,
                False,
                root_side,
                ctx,
                use_ordering,
            )
        finally:
            state.undo_move(record)

        if score > best_score:
            best_score = score
            best_move = move
        if score > alpha:
            alpha = score

    return best_move, best_score


class AlphaBetaAI(BaseAI):
    """Minimax kết hợp cắt tỉa Alpha-Beta cơ bản (Mức Trung bình)."""

    def __init__(self, depth: int = 3) -> None:
        self.depth = depth
        self.name = f"Alpha-Beta (D={depth})"

    def choose_move(self, state: GameState) -> tuple[Move | None, SearchStats]:
        """Tìm nước đi tối ưu bằng cắt tỉa Alpha-Beta (phải khớp điểm Minimax)."""
        start = time.perf_counter()
        root_side = state.turn
        legal_moves = generate_legal_moves(state)
        status = check_terminal(state, legal_moves)
        term_score = _terminal_score(status, root_side, self.depth)

        if term_score is not None or not legal_moves:
            elapsed_ms = (time.perf_counter() - start) * 1000.0
            score = term_score if term_score is not None else 0.0
            return None, SearchStats(
                depth_reached=0,
                nodes=1,
                cutoffs=0,
                time_ms=elapsed_ms,
                score=score,
            )

        if self.depth <= 0:
            elapsed_ms = (time.perf_counter() - start) * 1000.0
            return legal_moves[0], SearchStats(
                depth_reached=0,
                nodes=1,
                cutoffs=0,
                time_ms=elapsed_ms,
                score=evaluate(state, root_side),
            )

        ctx = _SearchContext()
        best_move, best_score = _search_root(
            state=state,
            moves=legal_moves,
            depth=self.depth,
            root_side=root_side,
            ctx=ctx,
            use_ordering=False,
        )
        elapsed_ms = (time.perf_counter() - start) * 1000.0
        return best_move, SearchStats(
            depth_reached=self.depth,
            nodes=ctx.nodes,
            cutoffs=ctx.cutoffs,
            time_ms=elapsed_ms,
            score=best_score,
        )


class AlphaBetaOrderedAI(BaseAI):
    """Alpha-Beta + Move Ordering + tùy chọn Iterative Deepening theo thời gian (Mức Khó)."""

    def __init__(self, max_depth: int = 5, time_limit_ms: float | None = 1500.0) -> None:
        self.max_depth = max_depth
        self.time_limit_ms = time_limit_ms
        self.name = f"Alpha-Beta Ordered (D<={max_depth})"

    def choose_move(self, state: GameState) -> tuple[Move | None, SearchStats]:
        """Tìm nước đi tốt nhất; nếu time_limit_ms is None thì duyệt cố định tới max_depth."""
        start = time.perf_counter()
        root_side = state.turn
        legal_moves = generate_legal_moves(state)
        status = check_terminal(state, legal_moves)
        term_score = _terminal_score(status, root_side, self.max_depth)

        if term_score is not None or not legal_moves:
            elapsed_ms = (time.perf_counter() - start) * 1000.0
            score = term_score if term_score is not None else 0.0
            return None, SearchStats(
                depth_reached=0,
                nodes=1,
                cutoffs=0,
                time_ms=elapsed_ms,
                score=score,
            )

        ordered_moves = order_moves(state, legal_moves)

        if self.max_depth <= 0:
            elapsed_ms = (time.perf_counter() - start) * 1000.0
            return ordered_moves[0], SearchStats(
                depth_reached=0,
                nodes=1,
                cutoffs=0,
                time_ms=elapsed_ms,
                score=evaluate(state, root_side),
            )

        # Chế độ độ sâu cố định (phục vụ test khớp điểm & benchmark)
        if self.time_limit_ms is None:
            ctx = _SearchContext()
            best_move, best_score = _search_root(
                state=state,
                moves=ordered_moves,
                depth=self.max_depth,
                root_side=root_side,
                ctx=ctx,
                use_ordering=True,
            )
            elapsed_ms = (time.perf_counter() - start) * 1000.0
            return best_move, SearchStats(
                depth_reached=self.max_depth,
                nodes=ctx.nodes,
                cutoffs=ctx.cutoffs,
                time_ms=elapsed_ms,
                score=best_score,
            )

        # Chế độ Iterative Deepening có giới hạn thời gian
        deadline = start + self.time_limit_ms / 1000.0
        ctx = _SearchContext(deadline=deadline)
        best_move = ordered_moves[0]
        best_score = 0.0
        completed_depth = 0

        for d in range(1, self.max_depth + 1):
            # Đưa nước tốt nhất ở độ sâu trước (PV move) lên đầu để cắt tỉa sớm hơn
            current_moves = [best_move] + [m for m in ordered_moves if m != best_move]
            try:
                move_d, score_d = _search_root(
                    state=state,
                    moves=current_moves,
                    depth=d,
                    root_side=root_side,
                    ctx=ctx,
                    use_ordering=True,
                )
            except _SearchTimeout:
                break

            best_move = move_d
            best_score = score_d
            completed_depth = d

            # Đã tìm thấy đường thắng chắc chắn ở độ sâu nhỏ nhất thì dừng sớm
            if score_d >= WIN_SCORE:
                break

        elapsed_ms = (time.perf_counter() - start) * 1000.0
        return best_move, SearchStats(
            depth_reached=completed_depth,
            nodes=ctx.nodes,
            cutoffs=ctx.cutoffs,
            time_ms=elapsed_ms,
            score=best_score,
        )