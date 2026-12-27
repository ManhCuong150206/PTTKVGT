"""[GÓI 4] Worker chạy AI trên luồng nền QThread theo chuẩn moveToThread."""

from __future__ import annotations

from PySide6.QtCore import QObject, Signal, Slot


class AIWorker(QObject):
    """Chạy `ai.choose_move(state)` ở luồng phụ, gửi kết quả về Controller qua Signal."""

    move_ready = Signal(object, object)  # (Move | None, SearchStats)
    error_occurred = Signal(str)
    finished = Signal()

    @Slot(object, object)
    def run_search(self, ai: object, state_clone: object) -> None:
        """Thực thi tìm kiếm AI và phát tín hiệu kết quả an toàn luồng."""
        # TODO [Gói 4]:
        # try:
        #     move, stats = ai.choose_move(state_clone)
        #     self.move_ready.emit(move, stats)
        # except Exception as exc:
        #     self.error_occurred.emit(str(exc))
        # finally:
        #     self.finished.emit()
        raise NotImplementedError("TODO [Gói 4]: cài đặt AIWorker.run_search")
