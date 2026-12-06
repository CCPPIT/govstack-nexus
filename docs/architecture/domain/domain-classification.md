# مواصفة تصنيف Domains (Domain Classification)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | تصنيف مجالات المنصة: Core/Supporting/Generic — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.6-DOC-02 |
| **الخرج المرتبط** | DA-002 — Domain Classification |
| **الإصدار / الحالة** | 1.0 — Proposed (فرضية Discovery موثقة) |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.6 — هندسة طبقات Domain وApplication |

## الغرض

توثيق التصنيف الأولي للمجالات مع **الإقرار الصريح بأنه فرضية Product Discovery أولية** وليس نتيجة تحليل تجاري مكتمل — وآلية التحقق قبل اعتماد الحدود.

## النطاق

- **يشمل:** جدول التصنيف، حالة كل تصنيف، تسوية C-12.
- **لا يشمل:** حدود السياقات التفصيلية (DOC-03).

## التفاصيل التقنية

### 1) جدول التصنيف الأولي (§4) وحالته

| المجال | التصنيف المقترح | حالة التحقق |
|---|---|---|
| Government Service Design | **Core Candidate** | فرضية — تتحقق بتحليل قيمة المنتج |
| Building Block Composition | **Core Candidate** | فرضية |
| Interoperability Intelligence | **Core Candidate** | فرضية |
| Compliance Evaluation | **Core Candidate** | فرضية |
| Identity & Access | Supporting | ✅ **منفذ** (القالب المرجعي) |
| Organizations · Providers · Marketplace Catalog | Supporting | مقترح |
| Notifications | **Generic Candidate** | مقترح — مرشح لحل جاهز |
| Audit & Governance · Sandbox · Deployment Management | Supporting | مقترح |

### 2) تسوية C-12 — أولوية التنفيذ ≠ التصنيف

identity_access (Supporting) هي **الوحدة الوحيدة المنفذة** — كذلك لأنها أصغر مسار عمودي يثبت القالب DDD الكامل، **ليس** لأنها الأهم تجارياً؛ التصنيف Core/Supporting/Generic يبقى فرضية يراجعها مالك المنتج قبل اعتماد Context Boundaries (قيد §4 الصريح).

### 3) آلية التحقق من التصنيف

قبل اعتماد أي Core: (1) تحليل قيمة موثق من مالك المنتج، (2) مراجعة حدود نطاقية في DOC-03، (3) ADR عند التعارض — لا اعتماد صامت للتصنيف.

## الاعتماديات

- [ddd-strategy.md](ddd-strategy.md) · [bounded-context-catalog.md](bounded-context-catalog.md).
- [../../repository/repository-decisions.md](../../repository/repository-decisions.md) — C-12.

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| مراجعة Domain Classification | الجدول بحالته + قيد الفرضية + آلية التحقق |

## المراجع

1. خطة MVB-PH10.6 (§4).
2. [../../validation/phase-10.6-validation-report.md](../../validation/phase-10.6-validation-report.md).
