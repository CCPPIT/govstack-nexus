# مواصفة أمان CI — CI Security Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | أمان CI (D-111414 — §17) |
| **معرف الوثيقة** | MVB-PH11.1.14-D-111414 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.14 — ضمن 11.1 |

## الغرض

توثيق أمان مسار CI (§17) — **"يجب اعتبار CI بيئة تنفيذ حساسة، لأنها تتعامل مع كود المستودع والاعتمادات والأسرار والنتائج"** — بجرد فعلي.

## النطاق

المتطلبات العشرة · الـPRs غير الموثوقة · المرشحون الستة.

## التفاصيل التقنية

### 1) المتطلبات (§17.1 — العشرة)

Least Privilege Permissions · Secret Isolation · Secure Runner Configuration · Dependency Integrity · Artifact Access Control · Untrusted Pull Request Protection · Workflow Permissions Review · Third-Party Action Verification · Log Redaction · Auditability — **والجسد الحي نمطاً**: GitHub Actions الرسمية (actions/checkout@v4 نمط pinned majors) · صفر أسرار بالمستودع (فاحصات مستمرة سلفاً) · Log Redaction سلفاً (LDW-008) — والبقية بقرارات §26 (لا إضافة Secrets ولا تعديل Settings).

### 2) الـPull Requests غير الموثوقة (§17.2) والحرفية الحاكمة

Forks لا تحصل تلقائياً على: Production Secrets · Deployment Credentials · Private API Tokens · Sensitive Infrastructure · Privileged Repository Operations — **"يجب تصميم آلية تشغيل آمنة للاختبارات غير الموثوقة، وفصلها عن خطوات النشر أو الوصول إلى الأسرار"** — متسقة مع منع Mock بالإنتاج سلفاً (D-111317 نمطاً) وقاعدة الأسرار المطلقة (لا أسرار بالCI سلفاً — QG-008 نمطاً).

### 3) المرشحون (§17.3 — الستة)

Gitleaks (Secret Scanning) · Semgrep (SAST) · Bandit (Python Security) · CodeQL (Code Security) · OSV Scanner (Dependency Vulnerabilities) · Trivy (Container and Dependencies) — **"يجب تقييم هذه الأدوات وتحديد ما يتناسب مع حجم المشروع وسياساته"** — متسقة مع المرشحين السلفيين (CQ-006 SAST الأربعة · DEP-009 السبعة — لا flip — هذه الستة إطار الفحص التشغيلي بالمسار — Tool Selection: PENDING).

## الاعتماديات

[security-scanning-strategy.md](../../quality/security-scanning-strategy.md) — CQ-006 السلفي · [ci-dependency-quality-gates.md](../../dependencies/ci-dependency-quality-gates.md) — DEP-015 · قرار ADR-111416.

## معايير القبول

AC-17 (توثيق CI Security Requirements) — العشرة والفصل والحرفية الحاكمة.

## المراجع

- [../../../../../.github/workflows/ci.yml](../../../../../.github/workflows/ci.yml) — الحي المجمد · [quality-gates-policy.md](quality-gates-policy.md) — QG-008/009 · قرار ADR-111416.
