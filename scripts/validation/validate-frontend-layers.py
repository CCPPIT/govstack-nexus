#!/usr/bin/env python3
"""
============================================================================
فاحص حدود طبقات Feature-Sliced Design — GOVSTACK NEXUS
MVB-PH10.4 (FE-004 / AC-04) — بوابة جودة إلزامية في CI
يفحص استيرادات apps/web/src: اتجاه الطبقات + الـ Public API لكل Slice
الاستخدام: python scripts/validation/validate-frontend-layers.py   (من الجذر)
============================================================================
"""
import re  # تحليل عبارات الاستيراد
import sys  # رمز الخروج
from pathlib import Path  # المسارات

ROOT = Path(__file__).resolve().parents[2]  # جذر المستودع
SRC = ROOT / "apps/web/src"  # جذر مصادر تطبيق الويب

# مصفوفة الحدود المعتمدة (FE-004 §1): كل طبقة → الطبقات الدنيا المسموح استيرادها
ALLOWED = {
    "app": {"processes", "pages", "widgets", "features", "entities", "shared"},  # app يستخدم الجميع
    "processes": {"widgets", "features", "entities", "shared"},  # العمليات المتقاطعة
    "pages": {"widgets", "features", "entities", "shared"},  # تركيب الصفحات
    "widgets": {"features", "entities", "shared"},  # كتل الواجهة
    "features": {"entities", "shared"},  # إجراءات المستخدم
    "entities": {"shared"},  # نماذج الكيانات
    "shared": set(),  # الطبقة المشتركة لا تعتمد الأعلى
}

LAYERS = set(ALLOWED.keys())  # أسماء الطبقات السبع

PASSED: list[str] = []  # الناجحة
FAILED: list[str] = []  # الفاشلة

def check(name: str, ok: bool, detail: str = "") -> None:  # تسجيل فحص
    """إضافة للقائمة المناسبة وطباعة الرمز."""
    if ok:  # نجاح
        PASSED.append(name)  # للناجحة
        print(f"  ✓ {name}")  # النجاح
    else:  # فشل
        FAILED.append(f"{name} — {detail}".strip())  # للفاشلة
        print(f"  ✗ {name} — {detail}")  # الفشل

def layer_of(path: Path) -> str | None:  # تصنيف ملف
    """الطبقة الأولى تحت src أو None للملفات خارج الطبقات (middleware/types/styles)."""
    rel = path.relative_to(SRC)  # المسار النسبي
    if len(rel.parts) < 2:  # ملف جذر src (مثل middleware.ts)
        return None  # خارج التصنيف
    first = rel.parts[0]  # المقطع الأول (اسم الطبقة المرشح)
    return first if first in LAYERS else None  # طبقة معروفة أو None

def target_layer(spec: str) -> tuple[str | None, bool]:  # تصنيف هدف استيراد
    """إرجاع (الطبقة، هل الهدف داخل slice directory؟) من مواصفة الاستيراد @/layer/..."""
    if not spec.startswith("@/"):  # الاسم المستعار فقط
        return (None, False)  # غير قابل للتصنيف هنا
    parts = spec[2:].split("/")  # تقسيم بعد @/
    if not parts or parts[0] not in LAYERS:  # طبقة غير معروفة
        return (None, False)  # تجاهل
    layer = parts[0]  # الطبقة الهدف
    deep_into_slice = len(parts) > 2  # أعمق من layer/ملف = داخل مجلد slice (ممنوع عابراً للطبقات)
    return (layer, deep_into_slice)  # النتيجة

IMPORT_RE = re.compile(r"""(?:from|import)\s+["']([^"']+)["']""")  # أي عبارة استيراد

def scan() -> list[str]:  # المسح الشامل
    """مسح كل ملفات المصدر واكتشاف مخالفات الاتجاه والـ Public API."""
    violations: list[str] = []  # المخالفات
    if not SRC.exists():  # تطبيق غير موجود
        return ["apps/web/src غير موجود"]  # فشل صريح
    for src_file in SRC.rglob("*"):  # كل الملفات
        if src_file.suffix not in {".ts", ".tsx"}:  # مصادر TS فقط
            continue  # التالي
        file_layer = layer_of(src_file)  # طبقة الملف
        if file_layer is None:  # خارج الطبقات (middleware/types)
            continue  # التالي
        content = src_file.read_text(encoding="utf-8", errors="ignore")  # المحتوى
        rel = src_file.relative_to(ROOT)  # للمسار في التقرير
        for match in IMPORT_RE.finditer(content):  # كل الاستيرادات
            spec = match.group(1)  # مواصفة الاستيراد
            if spec.startswith("./") or spec.startswith("../"):  # استيراد نسبي
                resolved = (src_file.parent / spec).resolve()  # الهدف المطلق
                if not resolved.is_relative_to(SRC):  # هروب خارج src ممنوع
                    violations.append(f"{rel}: استيراد نسبي خارج src → {spec}")  # تسجيل
                    continue  # التالي
                target = layer_of(resolved)  # تصنيف الهدف (مع/بلا امتداد)
                if target is not None and target != file_layer:  # عبور طبقة عبر نسبي
                    if target not in ALLOWED[file_layer]:  # اتجاه غير مسموح
                        violations.append(f"{rel}: نسبي {spec} يعبر الطبقات ضد المصفوفة")  # تسجيل
                continue  # التالي
            target_layer_name, deep = target_layer(spec)  # تصنيف الهدف
            if target_layer_name is None:  # حزم خارجية @nexus/* أو مكتبات
                continue  # التالي
            if target_layer_name == file_layer:  # نفس الطبقة
                continue  # مسموح
            if target_layer_name not in ALLOWED[file_layer]:  # اتجاه ممنوع بالمصفوفة
                violations.append(f"{rel}: {file_layer} → {target_layer_name} مخالف للمصفوفة ({spec})")  # تسجيل
                continue  # التالي
            if deep:  # استيراد داخل slice directory من طبقة أخرى = كشف داخلي
                violations.append(f"{rel}: استيراد داخلي يتجاوز Public API ({spec}) — استخدم باريل الطبقة أو ملفاً علوياً")  # تسجيل
    return violations  # المخالفات

def main() -> int:  # الرئيسية
    """تنفيذ الفحص وطباعة الخلاصة."""
    print("=" * 64)  # فاصل
    print("فاحص حدود طبقات FSD — Frontend Layers (MVB-PH10.4)")  # العنوان
    print("=" * 64)  # فاصل
    violations = scan()  # المسح الفعلي
    check("اتجاه الطبقات مطابق للمصفوفة", not any("مخالف للمصفوفة" in v for v in violations), "انظر المخالفات")  # الاتجاه
    check("Public API لكل Slice محترم", not any("Public API" in v for v in violations), "انظر المخالفات")  # الـ API
    check("لا هروب نسبي خارج src", not any("خارج src" in v for v in violations), "انظر المخالفات")  # الهروب
    if violations:  # طباعة التفاصيل
        print("\nالمخالفات:")  # عنوان
        for v in violations:  # سطر لكل مخالفة
            print(f"  - {v}")  # التفصيل
    print(f"\nالنتيجة: نجح {len(PASSED)} فحصاً | فشل {len(FAILED)} فحصاً")  # الخلاصة
    return 0 if not FAILED else 1  # رمز الخروج

if __name__ == "__main__":  # التنفيذ المباشر
    sys.exit(main())  # تشغيل
