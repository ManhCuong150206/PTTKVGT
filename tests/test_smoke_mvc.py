"""[KIỂM THỬ] Kiểm tra nhanh khung repo & ranh giới MVC (chạy xanh ngay từ Ngày 1)."""

from __future__ import annotations

import ast
from pathlib import Path

from src.core.constants import (
    BLUE,
    BLUE_GENERAL,
    CENTER,
    N_POINTS,
    RED,
    RED_GENERAL,
    V1_BLUE_SOLDIERS,
    V1_RED_SOLDIERS,
    V2_GENERAL_SLOTS,
    enemy,
    idx,
    rc,
)

ROOT = Path(__file__).resolve().parent.parent


def test_constants_sanity() -> None:
    assert N_POINTS == 25
    assert CENTER == idx(2, 2) == 12
    assert rc(CENTER) == (2, 2)
    assert enemy(RED) == BLUE and enemy(BLUE) == RED
    assert len(V1_RED_SOLDIERS) == 9
    assert len(V1_BLUE_SOLDIERS) == 9
    assert V2_GENERAL_SLOTS == (2, 6, 8)
    assert RED_GENERAL == 2 and BLUE_GENERAL == -2


def _iter_imports(py_file: Path) -> set[str]:
    tree = ast.parse(py_file.read_text(encoding="utf-8"), filename=str(py_file))
    mods: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                mods.add(alias.name)
        elif isinstance(node, ast.ImportFrom) and node.module:
            mods.add(node.module)
    return mods


def test_mvc_model_has_no_qt_imports() -> None:
    """Đảm bảo tầng Model (src/core, src/ai) không bao giờ import PySide6/PyQt6."""
    for folder in (ROOT / "src" / "core", ROOT / "src" / "ai"):
        for py_file in folder.rglob("*.py"):
            mods = _iter_imports(py_file)
            bad = [m for m in mods if m.startswith(("PySide6", "PyQt6", "src.views", "src.controllers"))]
            assert not bad, f"{py_file} vi phạm MVC (import {bad})"


def test_mvc_view_does_not_import_rules_or_ai() -> None:
    """Đảm bảo tầng View (src/views) không gọi thẳng rules/ai."""
    for py_file in (ROOT / "src" / "views").rglob("*.py"):
        mods = _iter_imports(py_file)
        bad = [m for m in mods if m.startswith(("src.ai", "src.core.rules", "src.core.state", "src.core.board"))]
        assert not bad, f"{py_file} vi phạm MVC (import {bad})"
