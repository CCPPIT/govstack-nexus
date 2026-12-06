# معمارية إدارة الأسرار — Secrets Management Architecture

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | إدارة الأسرار (CFG-006 — الخرج CFG-D06 · §10) |
| **معرف الوثيقة** | MVB-PH11.1.9-CFG-006 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.9 — ضمن 11.1 |

## الغرض

توثيق معمارية إدارة الأسرار (§10) — الفئات الست ودورة الحياة السباعية والمتطلبات العشرة والخيارات الستة — بالحرفية: **"لا يعني ذكر هذه الخيارات اعتماد مزود معين"** — بجرد فعلي للحالة الحالية.

## النطاق

الفئات الستة · الدورة السباعية · المتطلبات العشرة · الخيارات الستة · الجسد.

## التفاصيل التقنية

### 1) فئات الأسرار (§10.1 — الستة)

Application Secrets (Django Secret Key) · Database Secrets (Database Password) · Authentication Secrets (Signing Keys) · Integration Secrets (External API Keys) · Infrastructure Secrets (Service Credentials) · Storage Secrets (Object Storage Credentials) — والجسد: placeholders بالقالب لكل فئة (SECRET_KEY · POSTGRES_PASSWORD · EXTERNAL/AI_API_KEY · STORAGE_S3) — بلا قيم حقيقية (فحص آلي).

### 2) دورة حياة السر (§10.2 — السباعية الحرفية)

Secret Generation → Secure Storage → Authorized Access → Runtime Injection → Monitoring and Audit → Rotation → Revocation — والمراحل المنفذة حالياً: التوليد اليدوي الموجه (placeholder) والحقن التشغيلي (env_file) — والبقية (Storage مؤسسي · Audit · Rotation · Revocation) بقرار معتمد (Secrets Management Setup: NOT AUTHORIZED — §24).

### 3) المتطلبات العشرة (§10.3 — الحرفية) مقابل الجسد

| المتطلب | الحالة |
|---|---|
| لا تخزن الأسرار داخل Git | منفذ — لا .env + placeholders + .gitignore |
| لا تضع الأسرار داخل Docker Images | منفذ — .dockerignore (**/.env) + env_file تشغيلي |
| لا تكتب الأسرار في Logs | منفذ — حقول السجل الأربعة (BE-013) |
| لا تشارك الأسرار عبر الرسائل أو المستندات العامة | قيد سياسة الفريق — لا أسرار بالتوثيق |
| استخدم أقل الصلاحيات | معيار التطبيق مع أي Secret Store |
| افصل الأسرار حسب البيئة | منفذ — قوالب ×3 + Critical Rule (CFG-002) |
| حدد مالك كل سر | سمة Owner بمعيار التوثيق (CFG-014) |
| وثق دورة حياة الأسرار | هذا التصميم — التنفيذ بقرار |
| ضع سياسة Rotation | مرحلة الدورة بقرار معتمد |
| ألغِ الأسرار التي لم تعد مستخدمة | Revocation بقرار |

### 4) خيارات التخزين (§10.4 — الستة بالتقييم الحرفي)

Local Environment Variables (**Development — Simple**) · Local Secret Files (**Development — Requires Protection**) · Docker Secrets (**Compatible Docker Deployments — Context-Dependent**) · Cloud Secret Manager (**Staging / Production — Strong Candidate**) · Dedicated Vault (**Advanced Secret Management — Future Evaluation**) · CI Secret Store (**CI/CD — Required When CI Uses Secrets**) — والحرفية الحاكمة: **"لا يعني ذكر هذه الخيارات اعتماد مزود معين"** — والاعتماد (أي خيار) بقرار معتمد — وCI الحالي بلا أسرار أصلاً (CI Secret Store غير مطلوب بعد).

### 5) الاستراتيجية المستهدفة

نمط placeholders+env_file نمطاً معتمداً للتطوير — والانتقال لمزود (Cloud Secret Manager المرشح الإنتاجياً وفق التقييم) بقرار ADR-11204 معتمد مع فرع سلسلة الأسرار السلفية (BE-010 · ADR-11182 · ADR-11204) — بلا إنشاء Secret Store الآن (§24).

## الاعتماديات

[../backend/secrets-management-policy.md](../backend/secrets-management-policy.md) — BE-010 · [../containers/security-checklist.md](../containers/security-checklist.md) — SEC-CON-005 · [configuration-security-checklist.md](configuration-security-checklist.md) — CFG-015 · قرار ADR-11204.

## معايير القبول

AC-07 (تحديد Secret Management Strategy) — الستة والسباعية والعشرة والستة بالحرفية.

## المراجع

- [configuration-readiness-report.md](configuration-readiness-report.md) — Secret Leakage (Critical) · [../workflow/error-recovery-specification.md](../workflow/error-recovery-specification.md) — المبادئ.
