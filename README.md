# Cờ Tướng Quân — Nhóm 1 (Python + PySide6 · MVC)

Ứng dụng trò chơi **Cờ Tướng Quân** (Bài tập lớn cuối kỳ môn Phân tích Thiết kế Giải thuật), xây dựng bằng **Python 3.11+**, giao diện **PySide6**, kiến trúc **MVC** tách biệt hoàn toàn logic lõi/AI khỏi giao diện.

## 1. Cài đặt môi trường

```bash
git clone https://github.com/ManhCuong150206/PTTKVGT
cd co_tuong_quan
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# Cài thư viện:
pip install -r requirements.txt
```

## 2. Chạy ứng dụng & kiểm thử

```bash
# Chạy kiểm thử tự động (chỉ cần pytest, không cần PySide6)
pytest -v

# Chạy ứng dụng desktop PySide6
python main.py
```

## 3. Kiến trúc MVC

- `src/core/` — **[Model]** Đồ thị bàn cờ 25 đỉnh, trạng thái, luật chơi (100% Python thuần).
- `src/ai/` — **[Model]** Greedy, Minimax, Alpha-Beta + Move Ordering, hàm lượng giá `H(S)` (100% Python thuần).
- `src/controllers/` — **[Controller]** `AppController`, `GameController`, `AIWorker (QThread)` và `contracts.py`.
- `src/views/` — **[View]** PySide6 (`MainWindow`, `MenuView`, `BoardWidget`, `SidebarWidget`, `theme.py`).
- `tests/` — Kiểm thử tự động bằng `pytest`.
- `benchmarks/` — Script đo hiệu năng, AI tự đấu và vẽ biểu đồ `matplotlib`.

> **Quy tắc MVC bắt buộc:**
> - `src/core/` và `src/ai/` **tuyệt đối không** import `PySide6`.
> - `src/views/` **không** import `src/ai/` hay `src/core/rules.py` — chỉ giao tiếp với Controller qua `Signal` và `BoardSnapshot`.

## 4. Phân chia 5 gói code (Leader dựng khung, review PR, merge & test cuối)

| Gói | Nhánh Git | File phụ trách | Hạn PR |
|---|---|---|---|
| **Gói 1** — Core Model + Test | `feat/core-model` | `src/core/board.py`, `state.py`, `rules.py`, `tests/test_board_graph.py`, `test_state.py`, `test_rules.py`, `test_random_games.py` | T2 28/12 (`board+state`) · T3 29/12 (`rules+test`) |
| **Gói 2** — AI cơ sở & H(S) | `feat/ai-base-eval` | `src/ai/base.py`, `evaluator.py`, `greedy.py`, `minimax.py`, `tests/test_evaluator.py` | T4 30/12 |
| **Gói 3** — AI Alpha-Beta | `feat/ai-alphabeta` | `src/ai/alphabeta.py`, `factory.py`, `tests/test_ai_consistency.py` | T5 31/12 |
| **Gói 4** — Controller + Board UI | `feat/mvc-controller-board` | `main.py`, `src/controllers/app_controller.py`, `game_controller.py`, `ai_worker.py`, `src/views/main_window.py`, `board_widget.py` | T5 31/12 (PvP) · T6 01/01 (PvE) |
| **Gói 5** — Menu/Sidebar + Bench | `feat/view-menu-sidebar` & `feat/benchmarks` | Đợt 1: `src/views/theme.py`, `menu_view.py`, `sidebar_widget.py`<br>Đợt 2: `benchmarks/*` | Đợt 1: T4 30/12 · Đợt 2: T7 02/01 |

Xem chi tiết luật chơi tại [`docs/RULES.md`](docs/RULES.md).

## 5. Quy trình Git

1. **Cấm push thẳng lên `main`.**
2. Tạo nhánh riêng theo bảng trên: `git checkout -b feat/...`
3. Chỉ sửa đúng file thuộc gói của mình. Không tự đổi tên hàm trong contract.
4. Trước khi push: chạy `pytest -v`.
5. Tạo Pull Request về `main` và gắn Leader làm Reviewer.
