# نموذج عزل بيئات المشروع (Environment Isolation Model)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | نموذج عزل بيئات المشروع |
| **معرف الوثيقة** | MVB-PH11.1-DEA-009 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §22) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1 — ضمن MVB-PH11 (الأب معتمد ببوابة §26) |

## الغرض

فصل بيئات المشروع الأربع (§12) باحتياجاتها الست لكل بيئة — Environment Isolation (§2) — بلا تهيئة بيئة جديدة (§21).

## النطاق

الأغراض الحرفية والاحتياجات الست والمطابقة الفعلية لإعدادات settings وplaceholders البنية.

## التفاصيل التقنية

### شجرة البيئات (§12 حرفياً)

```text
GOVSTACK NEXUS
+-- LOCAL DEVELOPMENT (بناء الميزات وتجربة التغييرات)
+-- AUTOMATED TESTING (التحقق من الكود والسلوك)
+-- STAGING (محاكاة بيئة الإصدار قبل الإنتاج)
+-- PRODUCTION (خدمة المستخدمين الفعليين)
```

### الاحتياجات الست لكل بيئة (§12 حرفياً)

**Independent Configuration · Independent Credentials · Controlled Access · Logging Policy · Security Controls · Data Management Policy** — وكلها تصميمية: لا تهيئة فعلية لأي بيئة في هذه المرحلة.

### المطابقة الفعلية (Repository Inspection)

| البيئة | الأدلة القائمة |
|---|---|
| Local Development | settings/development.py + .env المحلي (من .env.example بقواعد [مطلوب]/[اختياري]) + placeholder بinfrastructure/environments/development/ |
| Automated Testing | settings/testing.py — SQLite :memory: — MD5 hasher — Celery EAGER — معزولة كلياً عن Production |
| Staging | placeholder هيكلي (infrastructure/environments/staging/ بREADME + .env.example) — **staging.py بconfig/settings غائبة تصميمياً** وتنشأ عند الحاجة المعتمدة حصراً |
| Production | settings/production.py — **يرفض الإقلاع بمتغيرات مطلوبة ناقصة** + placeholder هيكلي (environments/production/) |

### قواعد العزل

1. الاعتماديات منفصلة عن بيئة الاختبار (Dependency Isolation — §2) والتحقق الحي: 22 اختباراً بلا قاعدة حقيقية ولا شبكة.
2. الأسرار بلا Git نهائياً — و.env فعلي مجهول (§14/§21).
3. placeholder الأسرار الدقيقة (API keys/DB users) ليست اعتماداً — بيانات توضيحية بالقوالب حصراً.

## الاعتماديات

[DEV-DEL-005 تهيئة البيئات](../devops/environment-configuration.md) · [DEV-DEL-014 مواصفة الأسرار](../devops/secrets-management-specification.md) · ADR-11112 (استراتيجية عزل البيئات) · BIR-012 (تكامل الإعدادات — سجلات 10.8).

## معايير القبول

- **AC-09**: تحديد Environment Isolation — الشجرة والاحتياجات الست والمطابقة أعلاه.
- settings ×5 كما هي — staging.py تنشأ بقرار معتمد فقط (§21 حرفياً).

## المراجع

1. [مواصفة قاعدة البيانات](database-environment-specification.md) — DEA-005 (فصل قواعد البيئات).
2. [ADR-11112 Environment Isolation Strategy](../../decisions/ADR-11112-environment-isolation-strategy.md).
