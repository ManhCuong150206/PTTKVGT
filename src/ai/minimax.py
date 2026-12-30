from __future__ import annotations

import random
import time

from src.ai.base import BaseAI, SearchStats
from src.ai.evaluator import evaluate
from src.core.constants import WIN_SCORE, enemy
from src.core.rules import GameResult, check_terminal, generate_legal_moves
from src.core.state import GameState, Move


class MinimaxAI(BaseAI):
    """AI Minimax thuần không cắt tỉa (mốc đối chứng benchmark)."""

    name = "MinimaxAI"

    def __init__(self, depth: int = 3) -> None:
        if depth < 1:
            raise ValueError("depth phải >= 1")
        self.depth = depth

    def choose_move(self, state: GameState) -> tuple[Move | None, SearchStats]:
        start = time.perf_counter()
        stats = SearchStats(depth_reached=self.depth)

        root_side = state.turn
        legal_moves = generate_legal_moves(state)
        terminal = check_terminal(state, legal_moves)

        if terminal != GameResult.ONGOING or not legal_moves:
            stats.score = evaluate(state, root_side)
            stats.time_ms = (time.perf_counter() - start) * 1000.0
            return None, stats

        best_moves: list[Move] = []
        best_score = float("-inf")

        for move in legal_moves:
            undo = state.make_move(move)
            try:
                score = self._minimax(
                    state=state,
                    depth=self.depth - 1,
                    root_side=root_side,
                    stats=stats,
                )
            finally:
                state.undo_move(undo)

            if score > best_score:
                best_score = score
                best_moves = [move]
            elif score == best_score:
                best_moves.append(move)

        chosen = random.choice(best_moves) if best_moves else None
        stats.score = best_score if chosen is not None else -float(WIN_SCORE)
        stats.time_ms = (time.perf_counter() - start) * 1000.0
        return chosen, stats

    def _minimax(
        self,
        state: GameState,
        depth: int,
        root_side: int,
        stats: SearchStats,
    ) -> float:
        stats.nodes += 1

        legal_moves = generate_legal_moves(state)
        terminal = check_terminal(state, legal_moves)

        if terminal == GameResult.DRAW:
            return 0.0
        if terminal == GameResult.RED_WIN:
            return float(WIN_SCORE + depth) if root_side == 1 else -float(WIN_SCORE + depth)
        if terminal == GameResult.BLUE_WIN:
            return float(WIN_SCORE + depth) if root_side == -1 else -float(WIN_SCORE + depth)

        if depth <= 0 or not legal_moves:
            return evaluate(state, root_side)

        is_max = state.turn == root_side

        if is_max:
            best = float("-inf")
            for move in legal_moves:
                undo = state.make_move(move)
                try:
                    val = self._minimax(state, depth - 1, root_side, stats)
                finally:
                    state.undo_move(undo)
                if val > best:
                    best = val
            return best

        best = float("inf")
        for move in legal_moves:
            undo = state.make_move(move)
            try:
                val = self._minimax(state, depth - 1, root_side, stats)
            finally:
                state.undo_move(undo)
            if val < best:
                best = val
        return best