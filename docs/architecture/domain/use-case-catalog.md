# فهرس حالات الاستخدام (Use Case Catalog)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | فهرس حالات الاستخدام الأولية وحالتها — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.6-DOC-10 |
| **الخرج المرتبط** | DA-010 — Use Case Catalog |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **المرحلة** | MVB-PH10.6 — هندسة طبقات Domain وApplication |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |

## الغرض

توثيق حالات الاستخدام بفصلها الثلاثي: **المنفذ المرجعي**، **المقترح**، وسياسة الربط بالمتطلبات قبل التنفيذ.

## النطاق

- **يشمل:** الفهرس، معايير إدخال Use Case، معيار التصميم.
- **لا يشمل:** تنفيذ أي Use Case أعمال (نطاق §18).

## التفاصيل التقنية

### 1) الفهرس — المنفذ المرجعي

| Use Case ID | الحالة | النمط | التفصيل |
|---|---|---|---|
| UC-IA-001 تسجيل مستخدم | ✅ منفذ | Command + Handler | RegisterUserCommand (5 مدخلات) → UserDTO؛ 3 اختبارات وحدة |
| UC-IA-002 جلب مستخدم | ✅ منفذ | Query + Handler | GetUserQuery(UUID) → UserDTO عبر عقد المستودع |

### 2) الفهرس — المقترح (أمثلة §7.1 — لا تنفذ الآن)

| Use Case ID | الفاعل | حالة الربط |
|---|---|---|
| UC-SD-001 Create Government Service Blueprint | Government Architect | 📋 مقترح — يُربط بمتطلبات المنتج المعتمدة قبل التنفيذ |
| UC-SD-002 Add Service Requirement | Government Architect | 📋 مقترح |
| UC-BC-001 Select Building Block | Government Architect | 📋 مقترح |
| UC-BC-002 Evaluate Block Compatibility | System / Architect | 📋 مقترح |
| UC-CP-001 Request Compliance Assessment | Compliance Assessor | 📋 مقترح |
| UC-MK-001 Search Building Block Catalog | Public / Government User | 📋 مقترح |

### 3) معايير دخول Use Case للفهرس كـ"معتمد"

(1) متطلب منتج معتمد يشير إليه، (2) Actor ومدخلات/مخرجات معرفة، (3) ثوابت مجال مرتبطة في DOC-08، (4) قرار وحدة الاستضافة — عندها فقط يُعتمد Command/Query وHandler (DOC-11).

## الاعتماديات

- [command-query-contracts.md](command-query-contracts.md) · [bounded-context-catalog.md](bounded-context-catalog.md).

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| تحديد Use Case Design Standards | الفهرس الثلاثي + معايير الدخول |

## المراجع

1. خطة MVB-PH10.6 (§7.1).
2. [../../validation/phase-10.6-validation-report.md](../../validation/phase-10.6-validation-report.md).
