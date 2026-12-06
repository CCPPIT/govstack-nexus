# المخطط الفيزيائي للعلاقات (Physical ERD — Pending Approval)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | ERD الفيزيائي — جدول PostgreSQL المعتمد المرجعي — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.4-PM-018 |
| **الخرج المرتبط** | PM-018 — خطوة 10.7.4.11 (بانتظار الاعتماد حرفياً) |
| **الإصدار / الحالة** | 1.0 — Proposed — **Pending Approval** (Database Schema: NOT APPROVED) |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **المرحلة** | MVB-PH10.7.4 — تصميم نموذج Persistence |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |

## الغرض

إنتاج ERD الفيزيائي بالنطاق المعتمد — جدول identity_access_users **كما منفذ فعلاً** (استيراد دقيق من الكود والترحيل 0001_initial) — **بلا أي إنشاء مخطط** (§27).

## النطاق

- **يشمل:** الجدول الفيزيائي الفعلي بأنواعه وقيوده وفهرسته، وقوائم الجداول المستقبلية.
- **لا يشمل:** إنشاء أي جدول أو نوع أو قيد جديد في القاعدة — التصميم فقط.

## التفاصيل التقنية

### 1) الجدول الفيزيائي المعتمد المرجعي (من 0001_initial — دقيق)

```mermaid
erDiagram
    identity_access_users {
        uuid id PK "UUIDField pk — default uuid4"
        varchar_255 email UK "EmailField — unique + db_index"
        varchar_100 first_name "CharField"
        varchar_100 last_name "CharField"
        varchar_255 password_hash "CharField — بصمة حصراً"
        varchar_32 status "CharField choices — default pending_activation"
        timestamptz created_at "DateTimeField default utc_now"
        timestamptz updated_at "DateTimeField null"
    }
```

| الخاصية الفيزيائية | القيمة الفعلية |
|---|---|
| db_table | `identity_access_users` (اصطلاح `<context>_<entity>` — PM-007) |
| المفتاح الأساسي | id — UUIDField (ADR-1073-004/ADR-1074-006 المقترح) |
| قيود التفرد | email UNIQUE (تفرد الأعمال — INV-IA) |
| الفهارس | email db_index (مبرر بنداً — PM-011 §3) |
| ترتيب افتراضي | ordering = -created_at |
| المفاتيح الأجنبية | **لا يوجد** — تجمع أحادي بلا علاقات (سجل العلاقات فارغ — يتسق مع التصميم) |

### 2) الجداول المستقبلية (أسماء توضيحية من الخطة — ليست قرارات مخطط)

أمثلة §5.1 (organizations_organization · organizations_organization_address · organizations_organization_contact) **استعراضية حصراً** — كل جدول مستقبلي يولد من تصميم سياقه المعتمد (10.7.4.5) ويعتمد اسمه النهائي قبل تنفيذ نموذجه (PM-007 §2).

### 3) عقد التحقق الفيزيائي (§22.1)

مالك لكل علاقة ✓ (وحدتا بلا علاقات) · لا دوران ✓ · العابرة مقصودة ✓ (لا FK عابر) · حد الاتساق ✓ · التفرد ✓ (email) · الحذف مبرر ✓ · **الحساسات معرّفة** ✓ (password_hash · email).

## الاعتماديات

- [../orm/orm-model-organization-standard.md](../orm/orm-model-organization-standard.md) · [../postgresql/version-compatibility-report.md](../postgresql/version-compatibility-report.md).
- [../../decisions/ADR-1074-005-physical-schema-organization.md](../../decisions/ADR-1074-005-physical-schema-organization.md).

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| ERD الفيزيائي بانتظار الاعتماد | الحالة Pending Approval + الإثبات §27 (لا تغيير مخطط) |

## المراجع

1. خطة MVB-PH10.7.4 (§22، §27).
2. [persistence-model-validation-report.md](persistence-model-validation-report.md) — PM-020.
