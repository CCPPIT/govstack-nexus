# جرد وحدات الباك إند (Backend Module Inventory)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | جرد وحدات الباك إند — مسؤوليات السياقات |
| **معرف الوثيقة** | MVB-PH10.8-BIR-003 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §23) |
| **المالك** | فريق معمارية GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH10.8 |

## الغرض

توثيق ملكية الوحدات — **"هذه التصنيفات فرضيات معمارية لا نطاق MVP معتمد"** (حرفياً §4.1) — وربط الجرد الحرفي بالجرد الفعلي للمستودع.

## النطاق

**جرد السياقات الحرفي §4.1 (14 سياقاً):** Identity & Access (Supporting) · Organizations (Supporting) · Providers (Supporting) · Marketplace Catalog (**Core candidate**) · Building Blocks (**Core candidate**) · Government Service Design (**Core candidate**) · Building Block Composition (**Core candidate**) · Interoperability (**Core candidate**) · Compliance (**Core candidate**) · Sandbox (Future) · Deployments (Future) · Workflows (Supporting) · Notifications (Supporting) · Audit & Governance (Supporting).

## التفاصيل التقنية

**متطلبات استقلال الوحدة العشرة حرفياً §4.2:** مسؤولية الأعمال · اللغة الشاملة · ملكية نموذج المجال · حالات استخدام التطبيق · عقود المستودعات · ملكية الاستمرارية · كشف API · عقود التكامل · متطلبات الأمن · متطلبات الاختبار — **والحرفية الحاكمة: "لا يجوز لأي وحدة أن تصل مباشرة إلى نماذج ORM الداخلية لوحدة أخرى بديلاً عن عقد صريح"** — **الخريطة الفعلية (فحص فعلي)**: 16 حزمة — identity_access المنفذة الوحيدة (44 ملفاً: domain/application/infrastructure/presentation) تحقق العشري بFakes وعقود REP — 15 حزمة هيكلية فارغة من 10.1 — وcountry_profiles وsoftware_products خارج الجرد الحرفي §4.1 (توفيق [BIR-002](architecture-reconciliation-report.md): يخضعان للعشري ذاته عند تفعيلهما).

## الاعتماديات

[BIR-002](architecture-reconciliation-report.md) · [REP-001/002](../repository-implementation/repository-architecture-specification.md) — العقود · [ADR-108-002](../../decisions/ADR-108-002-backend-module-ownership.md) · C-29.

## معايير القبول

- AC-03: ملكية وحدات الباك إند موثقة (الجرد الحرفي + العشري + الخريطة الفعلية).
- الحالة: Proposed — Pending Approval (بوابة §23).

## المراجع

MVB-PH10.8 §4 · REP-001/002 · C-29 · D-42.
