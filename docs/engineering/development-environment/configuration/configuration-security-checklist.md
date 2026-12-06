# قائمة فحص أمن التكوين — Configuration Security Checklist

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | قائمة الأمن (CFG-015 — الخرج CFG-D15 · §13 و§10.3 و§6.3 و§7.4) |
| **معرف الوثيقة** | MVB-PH11.1.9-CFG-015 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.9 — ضمن 11.1 |

## الغرض

توثيق أمن التكوين بحسب البيئة (§13) — المصفوفة السباعية — مع تجميع متطلبات الأمن المنفذة عبر §10.3/§6.3/§7.4 — بجرد فعلي للمصفوفة المنفذة.

## النطاق

المصفوفة السباعية · تجميع المتطلبات · الجسد.

## التفاصيل التقنية

### 1) مصفوفة الأمن حسب البيئة (§13 — السباعية ×الأربع)

| Control | Development | Testing | Staging | Production | الجسد |
|---|---|---|---|---|---|
| Debug | **Allowed** | Disabled by Default | Disabled | **Disabled** | منفذ — dev True · testing False ("محاكاة الإنتاج") · prod "معطل إلزامياً في الإنتاج" · staging فجوة |
| Real User Data | **Avoid** | Prohibited by Default | Controlled | Authorized | :memory: + synthetic (DBE-005/014) |
| Production Secrets | **Prohibited** | Prohibited | Separate | Authorized | **القاعدة الحرجة CFG-002** + placeholders |
| External APIs | Sandbox/Mock | Mock/Sandbox | Controlled | Approved | integrations توثيقية + EXTERNAL فارغة |
| Database | **Local/Isolated** | Dedicated Test DB | Separate | Protected | حاوية تطوير / :memory: / env الإنتاج |
| Logging | Developer Friendly | Test Focused | Controlled | Structured | LOG_FORMAT console/json بالقالب + BE-013 |
| Access | Developer | CI/Test Identity | Restricted | Least Privilege | صفر أسرار بالCI الحالي |

### 2) تجميع المتطلبات المنفذة (عبر الأقسام)

من §7.4 (الثمانية الخلفية — DEBUG إلزامياً · SECRET_KEY لكل بيئة · ALLOWED_HOSTS · CORS · لا كلمات بGit · تحقق البدء · بلا أسرار بالTracebacks) · من §6.3 (الستة الواجهية — بلا Private بالBundle · مراجعة المتغيرات العامة · "عدم اعتبار المتغير العام وسيلة حماية") · من §10.3 (العشرة الأسرية — منفذة سلفاً بالطبقات) · من §4.2 (**"يجب عدم وضع الأسرار ضمن Default Configuration"**) — والحرفية المركزية: Public Secret Exposure (**Critical** — §23) Frontend Security Review تعالج.

### 3) الاستراتيجية المستهدفة

المصفوفة السباعية معيار قبول أي بيئة (وstaging فجوتها بقرار إنشائها ADR-11199) — وكل ضابط يوثق بحالته — والتحقق الآلي (منع Debug بالإنتاج · صفر أسرار) مستمر بالفاحص.

## الاعتماديات

[environment-separation-specification.md](environment-separation-specification.md) — CFG-002 (القاعدة الحرجة) · [secrets-management-architecture.md](secrets-management-architecture.md) — CFG-006 · [../backend/backend-security-specification.md](../backend/backend-security-specification.md) — BE-016 · قرار ADR-11199/11204.

## معايير القبول

AC-12 (توثيق Environment Security) — السباعية ×الأربع بالجسد · AC-11 (تقاطع الفصل).

## المراجع

- [configuration-readiness-report.md](configuration-readiness-report.md) — Environment Mixing وDebug Enabled (Critical) · [../frontend/frontend-security-specification.md](../frontend/frontend-security-specification.md) — أمن الواجهة السلفي.
