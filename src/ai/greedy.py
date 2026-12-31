from __future__ import annotations

import random
import time

from src.ai.base import BaseAI, SearchStats
from src.ai.evaluator import evaluate
from src.core.constants import WIN_SCORE
from src.core.rules import GameResult, check_terminal, generate_legal_moves
from src.core.state import GameState, Move


class GreedyAI(BaseAI):
    """AI tham lam 1 bước (độ sâu D = 1)."""

    name = "GreedyAI"

    def choose_move(self, state: GameState) -> tuple[Move | None, SearchStats]:
        start = time.perf_counter()
        stats = SearchStats(depth_reached=1)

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
            stats.nodes += 1
            try:
                score = evaluate(state, root_side)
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