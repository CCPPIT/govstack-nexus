#!/usr/bin/env python3
"""
============================================================================
سكربت التدقيق الآلي للمرحلة 10.1 — Phase 10.1 Validation Script
GOVSTACK NEXUS — MVB-PH10.1 (REP-010 أدوات التحقق)
الغرض: التحقق الآلي من وجود واكتمال وثائق التخطيط الرسمية العشر وفق القسمين 13 و14 من الخطة
الاستخدام: python scripts/validation/validate-phase-10.1.py   (من جذر المستودع)
ملاحظة معمارية: هذا سكربت تدقيق للتوثيق وليس كود منتج — يتوافق مع قاعدة
"لا تعديل ملفات التنفيذ أثناء مرحلة التخطيط" لأنه أداة مراجعة لا أداة تنفيذ
============================================================================
"""
import sys  # قراءة وضبط رمز خروج السكربت
from pathlib import Path  # التعامل مع المسارات بأمان عبر الأنظمة

ROOT = Path(__file__).resolve().parents[2]  # جذر المستودع: ثلاثة مستويات فوق موضع السكربت

# الترويسة الإلزامية التي يجب أن تحملها كل وثيقة مواصفات (الحقول 1-7 من معايير التوثيق REP-007)
REQUIRED_METADATA = [
    "| **عنوان الوثيقة** |",  # الحقل 1: العنوان الرسمي
    "| **معرف الوثيقة** |",  # الحقل 2: المعرف الفريد
    "| **الإصدار** |",  # الحقل 3: رقم الإصدار
    "| **الحالة** |",  # الحقل 4: حالة دورة الحياة
    "| **المالك** |",  # الحقل 5: المالك المسؤول
    "| **تاريخ الإنشاء** |",  # الحقل 6: تاريخ الإنشاء
    "| **آخر تحديث** |",  # الحقل 7: تاريخ آخر تحديث
]

# الأقسام الست القياسية الإلزامية في كل وثيقة مواصفات (الحقول 8-13 تعرض كأقسام)
REQUIRED_SECTIONS = [
    "## الغرض",  # قسم الغرض
    "## النطاق",  # قسم النطاق
    "## التفاصيل التقنية",  # قسم التفاصيل التقنية
    "## الاعتماديات",  # قسم الاعتماديات
    "## معايير القبول",  # قسم معايير القبول
    "## المراجع",  # قسم المراجع
]

# وثائق المواصفات: (المسار النسبي، معرف الوثيقة المتوقع، فحوصات كلمات مفتاحية إضافية)
SPEC_DOCS = [
    ("docs/architecture/repository/repository-architecture.md", "MVB-PH10.1-DOC-01", ["govstack-nexus", "Monorepo", "GitHub", "C-01"]),  # REP-001 المعمارية
    ("docs/architecture/repository/repository-standards.md", "MVB-PH10.1-DOC-02", ["Conventional Commits", "SemVer", "CODEOWNERS"]),  # REP-002 المعايير
    ("docs/architecture/repository/naming-conventions.md", "MVB-PH10.1-DOC-03", ["kebab-case", "snake_case", "PascalCase", "UPPER_SNAKE_CASE"]),  # REP-003 التسميات
    ("docs/architecture/repository/git-workflow.md", "MVB-PH10.1-DOC-04", ["develop", "Conventional Commits", "hotfix/", "release/"]),  # REP-004 سير Git
    ("docs/architecture/repository/workspace-strategy.md", "MVB-PH10.1-DOC-05", ["pnpm", "Turborepo", "Circular Dependencies"]),  # REP-005 الـ Workspace
    ("docs/architecture/repository/dependency-policy.md", "MVB-PH10.1-DOC-06", ["Lockfiles", "Security Advisories", "Approval"]),  # REP-006 الاعتماديات
    ("docs/architecture/repository/documentation-standards.md", "MVB-PH10.1-DOC-07", ["Document ID", "Lifecycle", "Markdown"]),  # REP-007 التوثيق
    ("docs/architecture/repository/security-standards.md", "MVB-PH10.1-DOC-09", ["Least Privilege", "Branch Protection", "Secret Scanning"]),  # REP-009 الأمان
]

# قرارات ADR الرسمية للمرحلة: (المسار، معرف القرار)
ADR_DOCS = [
    ("docs/decisions/ADR-0001-monorepo-strategy.md", "ADR-0001"),  # استراتيجية Monorepo
    ("docs/decisions/ADR-0002-modular-monolith.md", "ADR-0002"),  # Modular Monolith
    ("docs/decisions/ADR-0003-frontend-framework.md", "ADR-0003"),  # إطار Frontend
    ("docs/decisions/ADR-0004-backend-framework.md", "ADR-0004"),  # إطار Backend
    ("docs/decisions/ADR-0005-api-first-strategy.md", "ADR-0005"),  # استراتيجية API-First
]

# الأقسام الخمسة الإلزامية في كل ADR وفق البنية الرسمية (القسم 10 من الخطة)
ADR_SECTIONS = [
    "## Context (السياق)",  # قسم السياق
    "## Decision (القرار)",  # قسم القرار
    "## Alternatives (البدائل)",  # قسم البدائل
    "## Consequences (النتائج)",  # قسم النتائج
    "## Approval (الاعتماد)",  # قسم الاعتماد
]

# سجل القرارات والتقارير المطلوبة: (المسار، الكلمات الإلزامية داخل الملف)
REGISTER_AND_REPORTS = [
    ("docs/architecture/repository/repository-decisions.md", ["Proposed", "مؤجلة", "C-04", "D-01"]),  # سجل القرارات الشامل
    ("docs/decisions/README.md", ["ADR-0001", "ADR-0005", "Proposed"]),  # فهرس القرارات المحدث
    ("docs/validation/phase-10.1-validation-report.md", ["REP-010", "AC-01"]),  # تقرير التحقق REP-010
    ("docs/reports/phase-10.1-completion-report.md", ["REP-001", "AC-10"]),  # تقرير الإكمال (AC-10)
]

PASSED = []  # قائمة أسماء الفحوصات الناجحة
FAILED = []  # قائمة أسماء الفحوصات الفاشلة مع التفصيل

def check(name: str, condition: bool, detail: str = "") -> None:  # دالة تسجيل نتيجة فحص واحد
    """تسجيل نتيجة الفحص في القائمتين مع طباعة الرمز المناسب."""
    if condition:  # عند نجاح الشرط
        PASSED.append(name)  # إضافة الفحص للناجحة
        print(f"  ✓ {name}")  # طباعة علامة النجاح
    else:  # عند فشل الشرط
        FAILED.append(f"{name} {detail}".strip())  # إضافة الفشل مع التفصيل
        print(f"  ✗ {name} — {detail}")  # طباعة علامة الفشل وسببه

def read_rel(rel: str) -> str | None:  # دالة قراءة ملف نسبي مع حماية من الغياب
    """قراءة محتوى ملف نسبي من جذر المستودع أو إرجاع None إن لم يوجد."""
    target = ROOT / rel  # بناء المسار الكامل
    if not target.exists():  # فحص وجود الملف أولاً
        return None  # الملف غير موجود
    return target.read_text(encoding="utf-8")  # إرجاع المحتوى بترميز UTF-8

def main() -> int:  # الدالة الرئيسية للتدقيق الشامل
    """تنفيذ مجموعات الفحص الأربعة وطباعة خلاصة معايير القبول ثم إرجاع رمز الخروج."""
    print("=" * 64)  # فاصل بصري علوي
    print("تدقيق خرجات المرحلة 10.1 — Repository Planning & Engineering Standards")  # عنوان التقرير
    print("=" * 64)  # فاصل بصري سفلي

    print("\n[1] وثائق المواصفات الثماني (ترويسة + أقسام + معرف + اتساق):")  # عنوان المجموعة الأولى
    for rel, doc_id, keywords in SPEC_DOCS:  # المرور على كل وثيقة مواصفات
        content = read_rel(rel)  # قراءة محتوى الوثيقة
        exists = content is not None  # فحص الوجود
        check(f"موجودة: {rel}", exists, "الملف غير موجود")  # فحص الوجود
        if not exists:  # إن لم توجد فلا فحوصات لاحقة لها
            continue  # الانتقال للوثيقة التالية
        squashed = "".join(content.split())  # إزالة كل المسافات: مقاومة لحشوات جداول prettier (تحديث 10.2)
        meta_ok = all("".join(m.split()) in squashed for m in REQUIRED_METADATA)  # فحص الترويسة بنفس الدلالة
        check(f"ترويسة كاملة: {doc_id}", meta_ok, "حقول الترويسة ناقصة")  # تسجيل نتيجة الترويسة
        sections_ok = all("".join(s.split()) in squashed for s in REQUIRED_SECTIONS)  # الأقسام بنفس الطريقة
        check(f"أقسام قياسية: {doc_id}", sections_ok, "أقسام ناقصة")  # تسجيل نتيجة الأقسام
        id_ok = doc_id in content  # فحص وجود معرف الوثيقة داخلها
        check(f"معرف موثق: {doc_id}", id_ok, "المعرف غير مذكور")  # تسجيل نتيجة المعرف
        missing_kw = [kw for kw in keywords if kw not in content]  # حصر الكلمات المفتاحية الغائبة
        check(f"اتساق المحتوى: {doc_id}", not missing_kw, f"نواقص: {missing_kw}")  # فحص الاتساق

    print("\n[2] قرارات ADR الرسمية الخمسة (بنية القسم 10):")  # عنوان المجموعة الثانية
    for rel, adr_id in ADR_DOCS:  # المرور على كل قرار
        content = read_rel(rel)  # قراءة محتوى القرار
        exists = content is not None  # فحص الوجود
        check(f"موجود: {adr_id}", exists, "الملف غير موجود")  # تسجيل فحص الوجود
        if not exists:  # إن لم يوجد فلا فحوصات لاحقة
            continue  # الانتقال للقرار التالي
        status_ok = "Status: Proposed" in content  # فحص سطر الحالة الرسمي
        check(f"حالة Proposed: {adr_id}", status_ok, "سطر Status: Proposed غائب")  # تسجيل الحالة
        sections_ok = all(s in content for s in ADR_SECTIONS)  # فحص الأقسام الخمسة الإلزامية
        check(f"بنية كاملة: {adr_id}", sections_ok, "أقسام ADR ناقصة")  # تسجيل البنية

    print("\n[3] سجل القرارات والتقارير:")  # عنوان المجموعة الثالثة
    for rel, keywords in REGISTER_AND_REPORTS:  # المرور على السجل والتقارير
        content = read_rel(rel)  # قراءة المحتوى
        exists = content is not None  # فحص الوجود
        check(f"موجود: {rel}", exists, "الملف غير موجود")  # تسجيل فحص الوجود
        if not exists:  # إن لم يوجد نتجاوز فحص الكلمات
            continue  # الانتقال للعنصر التالي
        missing_kw = [kw for kw in keywords if kw not in content]  # حصر الكلمات الغائبة
        check(f"محتوى مكتمل: {rel.split('/')[-1]}", not missing_kw, f"نواقص: {missing_kw}")  # فحص الكلمات

    print("\n[4] خلاصة معايير القبول (القسم 14 من الخطة):")  # عنوان المجموعة الرابعة
    doc01 = read_rel("docs/architecture/repository/repository-architecture.md") or ""  # محتوى وثيقة المعمارية
    ac_results = {  # خريطة المعايير وطريقة التحقق الآلي الحالية
        "AC-01": "govstack-nexus" in doc01,  # اسم المستودع موثق في وثيقة المعمارية
        "AC-02": "الحدود العليا التسعة" in doc01,  # جدول الحدود موثق
        "AC-03": read_rel("docs/architecture/repository/naming-conventions.md") is not None,  # مواصفة التسمية موجودة
        "AC-04": read_rel("docs/architecture/repository/git-workflow.md") is not None,  # مواصفة سير Git موجودة
        "AC-05": read_rel("docs/architecture/repository/workspace-strategy.md") is not None,  # مواصفة الـ Workspace موجودة
        "AC-06": read_rel("docs/architecture/repository/dependency-policy.md") is not None,  # سياسة الاعتماديات موجودة
        "AC-07": read_rel("docs/architecture/repository/documentation-standards.md") is not None,  # معايير التوثيق موجودة
        "AC-08": read_rel("docs/architecture/repository/security-standards.md") is not None,  # معايير الأمان موجودة
        "AC-09": read_rel("docs/decisions/ADR-0001-monorepo-strategy.md") is not None,  # قرارات ADR موثقة
        "AC-10": read_rel("docs/reports/phase-10.1-completion-report.md") is not None,  # تقرير الإكمال صادر
    }  # نهاية خريطة المعايير
    for ac_id, ok in ac_results.items():  # المرور على كل معيار
        check(f"{ac_id}", ok, "غير محقق آلياً")  # تسجيل نتيجة المعيار

    print("\n" + "=" * 64)  # فاصل خلاصة علوي
    print(f"النتيجة: نجح {len(PASSED)} فحصاً | فشل {len(FAILED)} فحصاً")  # سطر الخلاصة الرقمي
    if FAILED:  # عند وجود إخفاقات
        print("\nالإخفاقات:")  # عنوان قائمة الإخفاقات
        for item in FAILED:  # طباعة كل إخفاق
            print(f"  - {item}")  # سطر لكل إخفاق
        return 1  # رمز خروج فشل
    print("✅ خرجات المرحلة 10.1 مكتملة ومتسقة — الحالة: READY FOR APPROVAL (جاهزة للاعتماد)")  # رسالة النجاح
    return 0  # رمز خروج نجاح

if __name__ == "__main__":  # نقطة التنفيذ المباشر
    sys.exit(main())  # تشغيل التدقيق وإرجاع الرمز للنظام
