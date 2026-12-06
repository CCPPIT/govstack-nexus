# خط الأساس الأمني للتطوير (Development Security Baseline)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | خط الأساس الأمني للتطوير |
| **معرف الوثيقة** | MVB-PH11.1-DEA-011 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §22) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1 — ضمن MVB-PH11 (الأب معتمد ببوابة §26) |

## الغرض

توثيق خط الأساس الأمني لبيئة التطوير (§14) بمجالاته العشرة ومتطلباتها الحرفية — مقابلةً بالأدلة الفعلية — Least Privilege وEnvironment Isolation (§2).

## النطاق

المجالات العشرة — بلا أدوات أمنية جديدة ولا فحوص مثبتة (§21: أي أداة فحص ثغرات تسبقها مراجعة توافق وقرار معتمد).

## التفاصيل التقنية

### جدول المجالات العشرة (§14 حرفياً — بالأدلة الفعلية)

| المجال الأمني | المتطلب الحرفي | الأدلة الفعلية بالمستودع |
|---|---|---|
| Secrets | **No Secrets in Git** | .gitignore يغطي .env وصيغه — صفر أسرار مدققاً — .env.example توضيحي حصراً |
| Access | **Least Privilege** | مبدأ §2 المعتمد — أقل صلاحية لازمة لكل دور (تصميم) |
| Database | **Development Isolation** | testing.py بSQLite :memory: — عزل كلي عن Production — بيانات تركيبية حصراً |
| Dependencies | **Vulnerability Scanning** | **فجوة CI مسجلة** (DEV-DEL-012) — الأداة مرشحة تسبقها مراجعة توافق واعتماد |
| Containers | **Image Security Review** | صور Alpine رسمية + .dockerignore جذري + env_file بلا أسرار — المراجعة الدورية بقرار لاحق |
| Git | **Protected Branches** | المحفزات [main, develop] بقائمة CI (قرار D-06/REP-004) — إعداد الحماية بمستوى المستودع الفعلي متطلب التهيئة |
| CI | **Secure Workflow Permissions** | صلاحيات GITHUB_TOKEN الافتراضية — تقييد صريح متطلب قرار لاحق موثق |
| Logs | **Sensitive Data Redaction** | BE-013 + ISA-017 (سجلات 10.8/11) — OpenTelemetry لاحقاً بقرار |
| Configuration | **Environment Separation** | settings ×5 مفصولة — رفض-إقلاع production بمتغيرات ناقصة |
| Developer Access | **Controlled Permissions** | أذونات المستودع بأدوار — جهاز المطور بلا Production Credentials حرفياً (§5.2) |

### الحوكمة الأمنية القائمة

[governance/security/](../../../governance/security/) و[governance/policies/engineering-standards.md](../../../governance/policies/engineering-standards.md) (معايير الهندسة) و[SECURITY.md](../../../SECURITY.md) (سياسة الإبلاغ) — والأمن عبر ISA ×25 (سجلات 10.8) مستمرة ومحققة آلياً.

### قواعد الخط الأساس

1. لا أسرار بالمستودع نهائياً — والتحقق آلي بالمحققين (صفر سلاسل ممنوعة).
2. أداة أمنية جديدة (فحص ثغرات · فحص صور) = قرار ADR معتمد قبل التثبيت (Simplicity First + §21).
3. الفجوتان المسجلتان (فحص الثغرات · صلاحيات CI الصريحة) جزء من خارطة تعزيز مستقبلية معتمدة البوابة — ليستا عيوباً بحاجة إصلاح فوري.

## الاعتماديات

[DEV-DEL-014 مواصفة الأسرار](../devops/secrets-management-specification.md) · [DEV-DEL-010 خطة الجودة](../devops/code-quality-automation-plan.md) · ADR-11113 (خط الأساس الأمني للتطوير).

## معايير القبول

- **AC-11**: مراجعة Development Security — الجدول العشري بالأدلة أعلاه.
- صفر أسرار فعلياً + صفر أداة أمنية مثبتة حديثاً (§21 حرفياً).

## المراجع

1. [نموذج عزل البيئات](environment-isolation-model.md) — DEA-009.
2. [ADR-11113 Development Security Baseline](../../decisions/ADR-11113-development-security-baseline.md).
