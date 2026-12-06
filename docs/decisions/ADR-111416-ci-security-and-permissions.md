# ADR-111416: أمان CI والصلاحيات (CI Security and Permissions)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111416 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) — **حالة §22 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.14 — ضمن 11.1 |

## السياق (Context)

§17.1: **"يجب اعتبار CI بيئة تنفيذ حساسة، لأنها تتعامل مع كود المستودع والاعتمادات والأسرار والنتائج"** — والمتطلبات العشرة وPRs غير الموثوقة (§17.2) والمرشحون الستة (§17.3) — والجسد: صفر أسرار بالمستودع (فاحصات مستمرة) وactions الرسمية pinned majors — و§26 (لا Secrets ولا تعديل Settings).

## بيان المشكلة (Problem)

أي أمان CI يُعتمد بلا تسرب؟

## محددات القرار (Decision Drivers)

الحرفية (CI بيئة حساسة) · العشرة (Least Privilege أولاً) · الفصل الخماسي للForks · §26.

## البدائل (Options)

1. **Secrets بالWorkflow** — مرفوض: §26 (إضافة Secrets محظور) + "No secrets in repository" سلفاً.
2. **Fork PR بكل الصلاحيات** — مرفوض: §17.2 صريح ("لا ينبغي منح هذه التغييرات وصولاً تلقائياً").
3. **بلا ضبط صلاحيات** — مرفوض: Least Privilege متطلب أول — والأسرار والنتائج حساسة.

## القرار المقترح (Proposed Decision)

أمان **CI-الحساس-الأدنى-الصلاحيات**: العشرة متطلبات أي Workflow مستقبلي — والForks بآلية آمنة منفصلة عن النشر والأسرار (§17.2 حرفياً) — والمرشحون الستة (Gitleaks · Semgrep · Bandit · CodeQL · OSV · Trivy) بأدوات قراراتها (متسقة مع سلف SAST/DEP — لا flip) — والLog Redaction وAuditability قيدان دائمان — التفصيل: [D-111414](../engineering/development-environment/testing/automation/ci-security.md).

## العواقب (Consequences)

إيجابية: المسار محصن — لا تسرب ولا صلاحيات زائدة. سلبية: بلا أدوات مسح مفعلة — بأدواتها.

## المخاطر (Risks)

Insecure CI Secrets (§25) — "Least Privilege" تعالج حرفياً.

## الأثر الأمني (Security Impact)

جوهر القرار — الأمن العشري والفصل الخماسي.

## الأثر التشغيلي (Operational Impact)

ci.yml كما هو (بلا secrets) — أي توسع بقرار.

## الأثر على الاختبار (Testing Impact)

QG-008/009 (الأسرار والأمن) Block — نتيجة هذه الاستراتيجية.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §27). — التفصيل: [D-111414](../engineering/development-environment/testing/automation/ci-security.md).
