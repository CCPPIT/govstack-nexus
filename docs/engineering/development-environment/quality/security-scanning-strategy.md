# استراتيجية الفحص الأمني — Security Scanning Strategy

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | الفحص الأمني (CQ-006 — الخرج D-111106 · §8) |
| **معرف الوثيقة** | MVB-PH11.1.11-CQ-006 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §22) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.11 — ضمن 11.1 |

## الغرض

توثيق استراتيجية SAST وفحص الأسرار (§8) — بالقاعدة الأمنية الحرفية: **"لا يجوز تخزين أسرار حقيقية داخل Git Repository أو ملفات الأمثلة أو Test Fixtures"** — بجرد فعلي للفجوة الكاملة.

## النطاق

التعريف · مجالات التحليل العشرة · المرشحون الأربعة · الأسرار · الفجوة.

## التفاصيل التقنية

### 1) التعريف (§8.1)

**SAST هو تحليل الكود المصدري بحثاً عن أنماط قد تؤدي إلى ثغرات أمنية دون الحاجة إلى تشغيل التطبيق** — طبقة Static Analysis Layer الأمنية (CQ-001).

### 2) مجالات التحليل (§8.2 — العشرة)

Injection (SQL Injection) · Authentication (Weak Patterns) · Authorization (Missing Access Controls) · Secrets (Hardcoded Credentials) · Cryptography (Weak Usage) · File Handling (Unsafe Operations) · Input Validation (Untrusted Input) · Deserialization (Unsafe Deserialization) · Error Handling (Sensitive Information Disclosure) · Django Security (Unsafe ORM or Framework Patterns) — والجسد يغطي جانباً منها: Error Handling (حقول السجل المحدودة BE-013) وSecrets (صفر أسرار بالفاحصات) — والبقية بأداة SAST بقرار.

### 3) المرشحون (§8.3 — بالحرفية)

Semgrep (Multi-language Static Analysis) · Bandit (Python Security Linting) · CodeQL (Advanced Code Security Analysis) · ESLint Security Plugins (Selected Frontend Security Patterns) — و**"الاختيار النهائي يعتمد على الترخيص، ودعم اللغات، والتكامل مع CI، والخصوصية، والتكلفة"** — والجرد الفعلي: **صفر أدوات SAST مثبتة أو مهيأة** (.semgrep غائب · لا Bandit بpyproject · لا CodeQL workflow — فحص آلي) — والاعتماد بقرار ADR-111107 (§20: تثبيت أدوات SAST محظور).

### 4) فحص الأسرار (§8.4) والقاعدة الأمنية

المنع الست (API Keys · Database Credentials · Private Keys · Access Tokens · Cloud Credentials · Signing Secrets) — والمرشحون الثلاثة (Gitleaks · detect-secrets · GitHub Secret Scanning بحسب الخطة والتوفر) — والقاعدة الأمنية الحرفية: **"لا يجوز تخزين أسرار حقيقية داخل Git Repository أو ملفات الأمثلة أو Test Fixtures"** — والجسد يطبقها فعلاً: placeholders حصراً (CFG-006 سلفاً: "لا أسرار حقيقية هنا أبداً" بالقالب) + فاحصات المراحل تفحص الأنماط الضارة (AKIA/sk-/PRIVATE KEY) بالوثائق والكود — والجسد متسق — والأداة (Gitleaks نمطاً) بقرار ADR-111108 — والتكامل مع Secret Rotation (CFG-006 السلفي — الدورة السباعية).

### 5) الاستراتيجية المستهدفة

SAST أداة واحدة للنظامين (لا تشغيل متعدد دون مبرر — §7.1 سلفاً) — وSecret Scanning خطاف/CI بقرار — والنتائج تمر الحوكمة (§10.3: تصنيف الخطورة وتوثيق الاستثناءات — False Positive Security Findings إرهاق المراجعين — §19) — والبوابة الأمنية ضمن QG-06/07 (CQ-008).

## الاعتماديات

[../configuration/secrets-management-architecture.md](../configuration/secrets-management-architecture.md) — CFG-006 · [../dependencies/vulnerability-scanning-strategy.md](../dependencies/vulnerability-scanning-strategy.md) — DEP-009 · [ci-quality-gates-specification.md](ci-quality-gates-specification.md) — CQ-008 · قرارات ADR-111107/111108.

## معايير القبول

AC-09 (تحديد SAST Evaluation Criteria) — المرشحون ومعايير الاختيار الخمسة · AC-10 (تحديد Secret Scanning Strategy) — الستة والقاعدة الأمنية بالحرفية.

## المراجع

- [../backend/backend-security-specification.md](../backend/backend-security-specification.md) — BE-016 · [phase-readiness-report.md](phase-readiness-report.md) — Secret Exposure (§19) · قرارات ADR-111107/111108.
