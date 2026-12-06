"""
============================================================================
اختبارات رسم وحدات المجال — GOVSTACK NEXUS (MVB-PH10.6 / DA-015 / §16.4)
عدم وجود دورات استيراد بين الوحدات + اتجاه النواة المشتركة
المصفوفات مطابقة لفاحص CI (validate-backend-layers.py) — مصدر واحد للقواعد
============================================================================
"""

import ast  # تحليل AST لبناء الرسم
from pathlib import Path  # المسارات

BACKEND_DIR = Path(__file__).resolve().parents[2]  # جذر apps/backend
MODULES_DIR = BACKEND_DIR / "modules"  # وحدات المجال
SHARED_DIR = BACKEND_DIR / "shared"  # النواة المشتركة


def module_edges() -> dict[str, set[str]]:
    """رسم الاستيراد العابر للوحدات (modules.X) من ملفات كل وحدة."""
    edges: dict[str, set[str]] = {}  # الرسم الناتج
    for module_dir in MODULES_DIR.iterdir():  # كل وحدة
        if not module_dir.is_dir():  # ملفات غير مجلدات
            continue  # التالي
        targets: set[str] = set()  # الأهداف
        for py_file in module_dir.rglob("*.py"):  # كل ملفاتها
            tree = ast.parse(py_file.read_text(encoding="utf-8", errors="ignore"))  # التحليل
            for node in ast.walk(tree):  # كل العقد
                spec = None  # المرشحة
                if isinstance(node, ast.ImportFrom) and node.module and node.level == 0:  # مطلق
                    spec = node.module  # المواصفة
                elif isinstance(node, ast.Import):  # import
                    for alias in node.names:  # الأسماء
                        parts = alias.name.split(".")  # التقسيم
                        if len(parts) >= 2 and parts[0] == "modules" and parts[1] != module_dir.name:  # وحدة أخرى
                            targets.add(parts[1])  # الهدف
                if spec:  # تحقق from
                    parts = spec.split(".")  # التقسيم
                    if len(parts) >= 2 and parts[0] == "modules" and parts[1] != module_dir.name:  # وحدة أخرى
                        targets.add(parts[1])  # الهدف
        edges[module_dir.name] = targets  # الحواف
    return edges  # الرسم


def test_no_circular_module_dependencies() -> None:
    """قاعدة §16.4: لا دورات استيراد بين وحدات المجال (DFS على الرسم)."""
    edges = module_edges()  # الرسم الفعلي
    white, gray, black = 0, 1, 2  # حالات العقد (أسماء دالة وفق N806)
    color = {n: white for n in edges}  # التهيئة
    cycles: list[list[str]] = []  # الدورات

    def dfs(node: str, path: list[str]) -> None:  # المسح
        color[node] = gray  # نشطة
        path.append(node)  # مسار
        for nxt in sorted(edges.get(node, set())):  # الأهداف
            if color.get(nxt) == gray:  # دورة
                cycles.append(path[path.index(nxt) :] + [nxt])  # تسجيل
            elif color.get(nxt) == white:  # جديدة
                dfs(nxt, path)  # مسح
        path.pop()  # تراجع
        color[node] = black  # إنهاء

    for node in sorted(edges):  # كل الوحدات
        if color[node] == white:  # غير مزارة
            dfs(node, [])  # مسح
    assert not cycles, f"دورات استيراد بين الوحدات: {cycles} — مخالفة معمارية"  # الرفض


def test_shared_kernel_does_not_depend_on_modules() -> None:
    """قاعدة الاتجاه: النواة المشتركة أساس للوحدات — لا تستوردها إطلاقاً."""
    for py_file in SHARED_DIR.rglob("*.py"):  # كل ملفات النواة
        tree = ast.parse(py_file.read_text(encoding="utf-8", errors="ignore"))  # التحليل
        for node in ast.walk(tree):  # كل العقد
            spec = None  # المرشحة
            if isinstance(node, ast.ImportFrom) and node.module and node.level == 0:  # مطلق
                spec = node.module  # المواصفة
            elif isinstance(node, ast.Import):  # import
                for alias in node.names:  # الأسماء
                    assert alias.name.split(".")[0] != "modules", f"{py_file}: النواة تستورد وحدة {alias.name}"  # الرفض
            if spec:  # تحقق from
                assert spec.split(".")[0] != "modules", f"{py_file}: النواة تستورد وحدة {spec}"  # الرفض
