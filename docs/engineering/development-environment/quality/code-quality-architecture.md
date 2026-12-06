# معمارية جودة الكود — Code Quality Architecture

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | معمارية الجودة (CQ-001 — الخرج D-111101 · §2 و§4 و§21 و§22) |
| **معرف الوثيقة** | MVB-PH11.1.11-CQ-001 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §22) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.11 — ضمن 11.1 |

## الغرض

توثيق معمارية منظومة جودة البرمجيات (§2 و§4) — والمبدأ الهندسي الحاكم: **"Code Quality must be automated, measurable, reviewable, and continuously enforced."** — بحيث **"يكون جودة الكود جزءاً من دورة التطوير نفسها، وليس مرحلة منفصلة تأتي بعد انتهاء البرمجة"** — بجرد فعلي للمنظومة القائمة.

## النطاق

الطبقات الخمس · سير العمل · المبدأ · الحوكمة الإحدى عشرية · الحالة.

## التفاصيل التقنية

### 1) الطبقات الخمس (§4.1) مقابل الجسد المنفذ

| Layer | Responsibility | الجسد |
|---|---|---|
| Standards Layer | تحديد معايير الكتابة | CQ-002/003 (معايير FE/BE) + تعليقات عربية إلزامية لكل سطر (معلنة بإعدادات ruff نفسها) |
| Developer Tooling Layer | أدوات المطور المحلية | pre-commit ×3 مستودعات + سكربتات الجذر (lint · format · typecheck · test عبر turbo) |
| Static Analysis Layer | التحليل الساكن | ruff (E/F/I/N/W) + ESLint Flat + tsc strict — منفذة فعلاً |
| Automated Validation Layer | الاختبارات والتحقق الآلي | pytest ×5 ملفات (22 passed) + vitest عبر turbo + فاحصا layers/module-graph |
| CI Governance Layer | فرض المعايير قبل الدمج | ci.yml (ruff check · ruff format --check · manage.py check · pytest · format:check · lint · test) |

### 2) سير العمل الهندسي (§4.2)

Developer Writes Code → Local Formatting → Linting → Static Type Checking → Security Analysis → Automated Tests → Pull Request → CI Quality Pipeline → All Quality Gates Passed? → (Yes) Code Review → Merge Approved / (No) Quality Failure → رجوع — والمبدأ المهم الحرفي: **"اجتياز الفحوصات الآلية لا يعني أن الكود صحيح وظيفياً أو آمناً بشكل مطلق؛ بل يعني أنه اجتاز مجموعة محددة من الفحوصات المعتمدة"** — قيد دائم على أي ادعاء جودة.

### 3) الحوكمة التنفيذية (§21 — الأحد عشر)

Planning → Specification → Tool Evaluation → Repository Inspection → Architecture Review → Approval → Implementation Authorization → Implementation → Validation → Audit → Documentation — والحالة الواقعة: المراحل 1-4 منجزة (التوثيق + التقييم + الجرد الفعلي) — والمرحلتان 6-7 معلقتان بالبوابة §22 (Implementation Authorization بعد الموافقة) — و§20: "كل ذلك يتطلب موافقة صريحة ومرحلة تنفيذ مستقلة بعد فحص المستودع".

### 4) الحالة الوضعية (§22 الحرفية)

**Status: PROPOSED — PENDING APPROVAL** · **Implementation: NOT STARTED** · **Repository Inspection: REQUIRED — منجز** · **Tool Installation: NOT AUTHORIZED** · **Configuration Changes: NOT AUTHORIZED** · **Toolchain Selection: PENDING EVALUATION** (mypy/Pyright وSAST — بقراراتها) — و"**No implementation has been performed or authorized.**" (§22 حرفياً).

## الاعتماديات

[frontend-coding-standards.md](frontend-coding-standards.md) — CQ-002 · [backend-coding-standards.md](backend-coding-standards.md) — CQ-003 · [ci-quality-gates-specification.md](ci-quality-gates-specification.md) — CQ-008 · [../dependencies/dependency-management-architecture.md](../dependencies/dependency-management-architecture.md) — DEP-001 السلفي.

## معايير القبول

AC-01 (توثيق معمارية Code Quality) — الطبقات والسير والحوكمة بالجسد والحرفيتين.

## المراجع

- [phase-readiness-report.md](phase-readiness-report.md) — CQ-014 · [../dependencies/dependency-readiness-report.md](../dependencies/dependency-readiness-report.md) — السلف.
