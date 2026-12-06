# نموذج ملكية البيانات (Data Ownership Model)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | نموذج الملكية المنطقية للبيانات بين السياقات — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.1-DOC-03 |
| **الخرج المرتبط** | ARD-003 — Data Ownership Model |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **المرحلة** | MVB-PH10.7.1 — مراجعة معمارية البنية التحتية |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |

## الغرض

اعتماد الملكية المنطقية للبيانات لكل Bounded Context — **وليس توصية بقواعد بيانات منفصلة** (§6 حرفياً): قاعدة PostgreSQL واحدة مع ملكية جداول صارمة.

## النطاق

- **يشمل:** جدول الملكية، قاعدة التسمية المسبوقة، قواعد الوصول، التعارضات.
- **لا يشمل:** استراتيجيات Schema/Tenancy النهائية (10.7.2 — مؤجلة D-22).

## التفاصيل التقنية

### 1) جدول الملكية المنطقية (وفق خريطة §6)

| السياق | البيانات المملوكة | بادئة الجداول المعتمدة |
|---|---|---|
| Identity & Access | Identity Data | `identity_access_*` ✅ منفذة (db_table=identity_access_users) |
| Organizations · Providers · Marketplace · Building Blocks · Service Design · Interoperability · Compliance · Sandbox · Deployments · Workflows · Notifications · Audit | بيانات السياق حصراً | `{module}_*` — تُعتمد عند إنشاء الوحدة |

### 2) قواعد الملكية في Modular Monolith (قاعدة PostgreSQL واحدة)

1. **Table Ownership صارم:** كل جدول تملكه وحدة واحدة — البادئة = اسم الوحدة (الدليل: identity_access_users).
2. لا وحدة تعدل بيانات وحدة أخرى مباشرة (لا UPDATE/INSERT عابر للحدود).
3. الوصول العابر (قراءة) فقط عبر **Integration Contracts** أو أحداث — لا QuerySet عابر (المفروض: منع استيراد كل عابر للوحدات منذ 10.6).
4. Source of Truth معرف لكل Business Concept (قاموس 10.6 DOC-05).
5. أي Cross-Module Query مستقبلية تحتاج قراراً موثقاً في Context Map (10.6 DOC-04).

### 3) القيود المعلقة (لا تُفترض قبل المراجعة — §7)

لا Shared Database Multi-Tenant ولا Schema-per-Tenant ولا Database-per-Tenant قبل مراجعة العزل والحوكمة — قرارات 10.7.2 (مؤجلة رسمياً D-22).

## الاعتماديات

- [../domain/context-map.md](../domain/context-map.md) · [../domain/bounded-context-catalog.md](../domain/bounded-context-catalog.md).
- [../../repository/repository-decisions.md](../../repository/repository-decisions.md) — D-22.

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| تحديد Data Ownership | جدول الملكية + القواعد الخمس + القيود المعلقة |

## المراجع

1. خطة MVB-PH10.7.1 (§6، §7).
2. [../../validation/phase-10.7.1-validation-report.md](../../validation/phase-10.7.1-validation-report.md).
