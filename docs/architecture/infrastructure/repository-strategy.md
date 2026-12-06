# استراتيجية المستودعات (Repository Strategy)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | استراتيجية نمط المستودع الانتقائي — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.1-DOC-06 |
| **الخرج المرتبط** | ARD-005/ARD-006 — Repository Strategy (ADR-1071-005) |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **المرحلة** | MVB-PH10.7.1 — مراجعة معمارية البنية التحتية |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |

## الغرض

اعتماد القرار: **Selective Repository Pattern** — لا مستودع لكل Model آلياً؛ المستودع عند حاجة Aggregate حقيقية، وQuery Services للقراءات المعقدة.

## النطاق

- **يشمل:** معايير إنشاء المستودع، مسؤولياته السبع، الانسجام مع قرارات 10.6.
- **لا يشمل:** التنفيذات الجديدة (10.7.6).

## التفاصيل التقنية

### 1) متى يُنشأ Repository (الخمسة المعتمدة — §9)

1. تحميل Aggregate (الجذر بكائناته) بالكامل.
2. حفظ Aggregate عبر الجذر.
3. إخفاء تفاصيل Persistence عن الداخل.
4. حماية Domain Boundaries.
5. اختبار Application Logic دون Database (Fakes).

عمليات القراءة المعقدة بلا حاجة Aggregate كامل (بحث/فلترة/ملخصات): **Query Services متخصصة** (DOC-10) — لا تضخيم المستودعات.

### 2) مسؤوليات المستودع السبع (10.7 §6.1 — المعتمدة للتنفيذ القادم)

Retrieve · Save · Update · Delete (حسب قواعد Domain) · Persistence Queries · Mapping · احترام حدود المعاملات — كل عقد مرتبط باحتياج Use Cases فعلية (10.6 DOC-12 قاعدة 4).

### 3) الانسجام مع القرارات السابقة (إثبات لا تعارض — AC §22)

| قرار 10.7.1 | مقابل 10.6 | الحكم |
|---|---|---|
| Selective Repository | DOC-12: لا Generic Repository بلا مبرر | متطابق |
| العقود بالجذور والـ VOs | DOC-12 قاعدة 2 | متطابق |
| Query Services للقراءة المعقدة | DOC-12 §3 سياسة القراءة | متطابق |

## الاعتماديات

- [../domain/repository-contracts.md](../domain/repository-contracts.md) · [query-architecture.md](query-architecture.md).

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| اعتماد Repository Strategy | المعايير الخمسة + السبع + جدول الانسجام |

## المراجع

1. خطة MVB-PH10.7.1 (§9) وخطة 10.7 (§6).
2. [../../decisions/ADR-1071-005-repository-strategy.md](../../decisions/ADR-1071-005-repository-strategy.md).
