# سياسة التعقيد وقابلية الصيانة — Complexity & Maintainability Policy

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | التعقيد والصيانة (CQ-007 — الخرج D-111107 · §9) |
| **معرف الوثيقة** | MVB-PH11.1.11-CQ-007 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §22) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.11 — ضمن 11.1 |

## الغرض

توثيق مراقبة التعقيد (§9) — **"يجب مراقبة تعقيد الكود بدلاً من الاعتماد على عدد الأسطر فقط"** — بالمقاييس الثمانية والقواعد السبع — بالحرفية: **"لا ينبغي فرض حدود رقمية عشوائية قبل تحليل Codebase وتحديد Baseline"** — بجرد فعلي.

## النطاق

المقاييس الثمانية · القواعد السبع · الجسد والفجوة.

## التفاصيل التقنية

### 1) المقاييس (§9.1 — الثمانية)

Cyclomatic Complexity (عدد مسارات القرار) · Cognitive Complexity (صعوبة فهم التدفق) · Code Duplication (نسبة التكرار) · Maintainability (سهولة التعديل) · Function Length (حجم الدوال) · Module Coupling (درجة الترابط) · Dependency Cycles (الدائرية) · Dead Code (غير المستخدم) — والجسد يقيس اثنين منها فعلاً: **Module Coupling وDependency Cycles** (فاحصا layers وmodule-graph يفرضان الاتجاه النازل وعدم الحلقات آلياً — وDependency Cycles ممنوعة بتصميم الوحدات 45) — والبقية بأداة تحليل بقرار ADR-111109 (§20).

### 2) القواعد الهندسية (§9.2 — السبع)

تجنب Functions ذات المسؤوليات المتعددة (Single Responsibility — CQ-002) · تقليل Nested Conditionals المعقدة · تقسيم الوحدات الكبيرة عند وجود مبرر · تجنب Abstraction غير الضرورية · عدم إنشاء Interfaces لمجرد زيادة عدد الطبقات · مراجعة Circular Dependencies (الفاحص المنفذ) · توثيق الاستثناءات المعمارية (درس الأقسام والسلاسل) — والحرفية الحاكمة: **"لا ينبغي فرض حدود رقمية عشوائية قبل تحليل Codebase وتحديد Baseline"** — والBaseline يبنى بعد قياس فعلي (بقرار) لا بنسبة افتراضية.

### 3) الجسد والفجوة

المنفذ: البنية الطبقية ذاتها تقييد هندسي (خمس طبقات · 45 وحدة · حدود مفحوصة) + ruff select F (unused — Dead Code جزئياً: F401/F841) + ruff format (Consistency) — والفجوة: لا أداة complexity مخصصة (radon/xenon نمطاً — غير مثبتة — §20) — والقاعدة: أي Threshold مستقبلي "بعد تحليل Codebase وتحديد Baseline" حرفياً — والتقسيم بقرار معماري لا آلي.

### 4) الاستراتيجية المستهدفة

المقاييس الثمانية لوحة القياس (CQ-012 — Complexity Trend) — والقياس الأول (Baseline) بقرار ADR-111109 بعد البوابة — والحدود "مرتبطة بمخاطر حقيقية" (Architecture Rule Overreach — §19) لا اعتباطية.

## الاعتماديات

[code-quality-architecture.md](code-quality-architecture.md) — CQ-001 (الفاحصان) · [quality-metrics-specification.md](quality-metrics-specification.md) — CQ-012 · قرار ADR-111109.

## معايير القبول

AC-11 (توثيق Complexity Policy) — الثمانية والسبعة بالحرفية والفجوة.

## المراجع

- [../backend/backend-structure-specification.md](../backend/backend-structure-specification.md) — BE-002 · [phase-readiness-report.md](phase-readiness-report.md) — Architecture Rule Overreach.
