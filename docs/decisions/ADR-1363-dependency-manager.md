# ADR-1363: مدير اعتماديات Python (Python Dependency Manager)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1363 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) — **حالة §21 الحرفية: Pending** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.4 — ضمن 11.1 |

## السياق (Context)

§1: **"Dependency Management: PENDING DECISION"** و§7.2 الأدوات الأربعة (pip Simple · Poetry Candidate · uv Candidate · pip-tools Candidate) بمعايير المقارنة السبعة — والقائم: pyproject.toml (القرار REP-007: "إدارة اعتماديات Python عبر pyproject.toml" — تعليق الملف الحرفي) + pip install ".[dev]" بCI وMakefile + قيود نطاقات صارمة (>=,<) — والسلف: ADR-1105 (المرحلة 11) وفجوة القفل المسجلة (سجل 11.1.1).

## بيان المشكلة (Problem)

أي أداة تحقق Reproducible Installation وDependency Locking دون كسر REP-007؟

## محددات القرار (Decision Drivers)

المعايير السبعة حرفياً (Windows · Python · Lockfile · Team Workflow · CI · Maintenance · Reproducibility) · §25 (لا تثبيت Dependencies) · تقاطع uv مع ADR-1361 · CI القائم pip-based.

## البدائل (Alternatives)

1. **إبقاء pip وحده دائماً** — مرفوض جزئياً: بلا Lockfile — فجوة القفل مفتوحة.
2. **Poetry فوراً** — مرفوض: §25 + المقارنة المعلقة — إعادة تعريف سير العمل.
3. **uv فوراً** — مرفوض: نفس البوابة — لكنه أقوى مرشح إن فاز بالمعايير مع ADR-1361.
4. **pip-tools فوراً** — مرفوض: نفس البوابة — مرشح للقفل التدريجي.

## القرار المقترح (Proposed Decision)

القائم (pyproject + pip + النطاقات) مرجع التشغيل الحالي المجمَّد (§25) — الحسم بالمقارنة الموحدة بمعايير §7.2 السبعة ([BE-019](../engineering/development-environment/backend/compatibility-audit-plan.md)) — والنتيجة تغلق فجوة القفل بقرار معتمد دون إعادة تعريف pyproject — التفصيل: [BE-004](../engineering/development-environment/backend/dependency-management-specification.md).

## العواقب (Consequences)

إيجابية: لا تثبيت الآن — مسار حسم واضح. سلبية: Locking فجوة مستمرة حتى الحسم (موثقة بسجل الفجوات).

## المخاطر (Risks)

Dependency Conflicts (High — §24) — Lockfile Strategy هي معالجة هذا القرار.

## الأثر الأمني (Security Impact)

قيود النطاقات + فحص الثغرات المعلق بقرار — التوريد الأمني.

## الأثر التشغيلي (Operational Impact)

CI (pip install ".[dev]") وMakefile يعملان كما هما — لا انقطاع.

## الأثر على الاختبار (Testing Impact)

بيئة الاختبار المعزولة تعيد بناءها بأمر واحد — Reproducibility مثبتة عملياً.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §26). — التفصيل: [BE-004](../engineering/development-environment/backend/dependency-management-specification.md).
