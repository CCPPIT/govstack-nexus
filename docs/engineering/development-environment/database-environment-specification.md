# مواصفة بيئة قاعدة البيانات (Database Environment Specification)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة بيئة قاعدة البيانات |
| **معرف الوثيقة** | MVB-PH11.1-DEA-005 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §22) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1 — ضمن MVB-PH11 (الأب معتمد ببوابة §26) |

## الغرض

توثيق معمارية بيئة قاعدة البيانات (§8): **"PostgreSQL هو الخيار المقترح للتخزين العلائقي"** (حرفياً) مع فصل البيئات الأربع — **والحرفية الصريحة: "لا يتم إنشاء قواعد بيانات أو مستخدمين أو جداول في هذه المرحلة"** (§8.3).

## النطاق

تدفق الوصول والحاويات الأربع وقواعدها السبع — بلا إنشاء جديد (§21: Creating Databases محظورة حرفياً) — والقائم من سابقة يوثق كما هو.

## التفاصيل التقنية

### تدفق الوصول (§8.1 حرفياً)

```text
Django Backend → Persistence Infrastructure → Database Access Layer → PostgreSQL
```

— والمطابقة الفعلية: modules/identity_access/infrastructure/persistence (Models + Mappers + Repository) بمعلمية ORM حصراً (ISA-005 — صفر raw SQL مدققاً).

### فصل البيئات (§8.2 حرفياً)

| البيئة | الغرض | الأدلة الفعلية |
|---|---|---|
| Development DB | التطوير المحلي | postgres:16-alpine بحاوية compose (nexus_pgdata) + init/01-init.sql قائم (امتدادا pg_trgm/unaccent للتطوير فقط) |
| Testing DB | الاختبارات الآلية | SQLite بالذاكرة (:memory:) بtesting.py — MD5 hasher — معزولة كلياً |
| Staging DB | التحقق قبل الإنتاج | placeholder هيكلي بinfrastructure/environments/staging/ (README + .env.example) — بلا قاعدة |
| Production DB | تشغيل النظام الفعلي | placeholder هيكلي بinfrastructure/environments/production/ — production.py يرفض الإقلاع بمتغيرات ناقصة |

**"كل بيئة يجب أن تمتلك إعدادات وصلاحيات واتصالات منفصلة"** (§8.2 حرفياً) — والفصل القائم بإعدادات settings ×5 (staging.py بconfig/settings غائبة تصميمياً وتنشأ عند الحاجة المعتمدة).

### القواعد السبع (§8.3 حرفياً)

1. **لا تستخدم Production Database للتطوير.**
2. لا تستخدم بيانات حقيقية حساسة في الاختبارات (بيانات تركيبية حصراً — بلا بيانات الحكومات الحقيقية).
3. يجب حماية **Connection Strings** (.env مجهول + رفض-إقلاع الإنتاج — صفر أسرار مدققاً).
4. يجب تحديد **Migration Governance** (ترحيل وحيد 0001 كما هو — أي ترحيل جديد يسبقه اعتماد — §7.3/§21).
5. يجب تحديد **Backup & Recovery Policy** (وثيقة مستقبلية — بلا تنفيذ).
6. يجب مراجعة **Tenant Isolation** (ISA-007: صفر tenant مدققاً — الفصل مستقبلي بقرار معماري معتمد).
7. يجب توثيق **Database Access Strategy** (الوصول عبر طبقة persistence حصراً — لا وصول مباشر من الواجهة — مصفوفة الحدود DEA-012).

## الاعتماديات

[DEV-DEL-008 مواصفة Docker](../devops/docker-architecture-specification.md) · ADR-11108 (استراتيجية قاعدة البيانات المحلية) · ADR-1107 (استراتيجية القاعدة المحلية — المرحلة 11).

## معايير القبول

- **AC-05**: تحديد Database Environment — الجدول والقواعد السبع أعلاه.
- **الحرفية الصريحة §8.3**: "لا يتم إنشاء قواعد بيانات أو مستخدمين أو جداول في هذه المرحلة" — والتحقق: ترحيل وحيد وinit.sql كما هما.

## المراجع

1. [مواصفة بيئة الخلفية](backend-environment-specification.md) — DEA-004.
2. [ADR-11108 Local Database Strategy](../../decisions/ADR-11108-local-database-strategy.md).
