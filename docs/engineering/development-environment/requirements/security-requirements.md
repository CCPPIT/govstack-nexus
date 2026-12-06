# متطلبات الأمن (Security Requirements)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | متطلبات الأمن — مع السجلات والمراقبة (DER-018) |
| **معرف الوثيقة** | MVB-PH11.1.1-DERA-013 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.1 — ضمن 11.1 (معتمدة ببوابة §22) |

## الغرض

حماية بيئة التطوير من التهديدات الثمانية (§16) ومتطلبات التسجيل والمراقبة (§19 — DER-018) — **"يجب ألا تستخدم بيانات حكومية أو شخصية حقيقية في التطوير إلا ضمن سياسة معتمدة ومصرح بها"** (حرفياً).

## النطاق

التهديدات الثمانية بالضوابط والأدلة + متطلبات المراقبة السبعة — بلا أدوات أمنية جديدة (§26 حرفياً).

## التفاصيل التقنية

### التهديدات الثمانية (§16 حرفياً — بالضوابط والأدلة)

| التهديد | الضابط | الدليل الفعلي |
|---|---|---|
| Credential Leakage | لا أسرار بGit + قوالب توضيحية حصراً | .gitignore (.env وصيغه) + صفر أسرار مدققاً آلياً |
| Unauthorized Database Access | عزل بيئات + وصول عبر طبقة persistence | SQLite :memory: للاختبارات + لا وصول واجهي مباشر (DEA-012) |
| Malicious Dependencies | حوكمة الإضافة الست + فحص أمني | DERA-007 §9.3 — الفحص الآلي فجوة مسجلة |
| Unsafe Containers | صور رسمية خفيفة + سياق مبني | Alpine رسمية + .dockerignore + مراجعة صور دورية مستقبلية |
| Insecure API Configuration | تحقق مركزي + نسخة مسارية | serializers + /api/v1/ + بنية أخطاء مشتركة |
| Sensitive Log Exposure | حجب البيانات الحساسة | BE-013 + ISA-017 + الحرفية أدناه |
| Cross-Environment Data Leakage | فصل كامل للبيئات | settings ×5 + لا بيانات حقيقية بالتطوير/الاختبار |
| Unauthorized CI Workflows | صلاحيات مضبوطة + مسار وحيد | ci.yml وحيد كما هو — تقييد GITHUB_TOKEN الصريح قرار مستقبلي موثق |

### متطلبات التسجيل والمراقبة (DER-018 — §19 حرفياً — سبعة)

| المتطلب | الحالة الفعلية |
|---|---|
| Structured Logs | تصميم BE-013 (المرحلة 10.8) — التنفيذ الموسع مستقبلي |
| Error Tracking | بنية الاستثناءات المشتركة — التتبع المركزي مستقبلي |
| Request Correlation | معرفات الطلب — تصميم مستقبلي بقرار |
| Service Health Checks | ✓ healthchecks بcompose (pg_isready) + /api/health/ |
| Database Connection Monitoring | عبر env مضبوطة — المراقبة الآلية مستقبلية |
| API Latency Monitoring | مستقبلية بقرار (OpenTelemetry لاحقاً — عرف المرحلة 11) |
| Resource Monitoring | مستقبلية (مرتبطة بتقييم Docker — DERA-009) |

**الحرفية الحاكمة §19: "يجب عدم تسجيل كلمات المرور أو Tokens أو البيانات الحساسة"** — و**§16: بيانات حكومية أو شخصية حقيقية لا تُستخدم في التطوير إلا ضمن سياسة معتمدة ومصرح بها** (والافتراضي: بيانات تركيبية حصراً).

## الاعتماديات

[خط الأساس الأمني DEA-011](../development-security-baseline.md) · [DEV-DEL-014 الأسرار](../../devops/secrets-management-specification.md) · [governance/security](../../../../governance/security/README.md) · [SECURITY.md](../../../../SECURITY.md).

## معايير القبول

- **AC-13**: تحديد Security Requirements — التهديدات الثمانية والمراقبة السبعة أعلاه.
- صفر أداة أمنية جديدة + صفر بيانات حقيقية (§26 حرفياً).

## المراجع

1. [DERS الوثيقة الأم](ders-development-environment-requirements.md).
2. سجلات ISA ×25 (docs/architecture/backend-integration/).
