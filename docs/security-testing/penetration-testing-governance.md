# حوكمة اختبار الاختراق — Penetration Testing Governance

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | حوكمة الاختراق (D-111819 — §23) |
| **معرف الوثيقة** | MVB-PH11.1.18-D-111819 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.18 — ضمن 11.1 |

## الغرض

توثيق الإطار الذي يجب أن يتم اختبار الاختراق داخله "وليست نشاطاً مفتوحاً" (§23) — والحرفية الحاكمة: **"لا تشمل هذه المرحلة تنفيذ Penetration Testing فعلياً"** — بجرد فعلي.

## النطاق

المبادئ السبعة · البيئات الأربع · دورة الحياة الخماسية.

## التفاصيل التقنية

### 1) مبادئ الحوكمة (§23.1 — السبعة)

Explicit Scope · Written Authorization · Defined Rules of Engagement · Isolated Test Environments · Defined Data Handling Rules · Clear Reporting and Escalation · No Production System Testing Without Approval — **والحرفية الحاكمة: "لا تشمل هذه المرحلة تنفيذ Penetration Testing فعلياً" — متسقة حرفياً مع منع §36 الحرفي ("إجراء Penetration Testing فعلي" خارج النطاق — لا flip)** — Penetration Testing: NOT AUTHORIZED بالحالة الختامية (D-111825).

### 2) البيئات والقواعد ودورة الحياة (§23.2 و§23.3 — الأربع والخماسية)

Isolated Security Lab (المفضلة) · Staging Environment · Designated Test Environment · Production (**"لا يجوز الاختبار على أنظمة الإنتاج دون تصريح مكتوب صريح"**) — وقواعد الاشتباك: نطاق الأنظمة المسموح اختبارها · الأنواع المسموحة · النوافذ الزمنية · إجراءات التوقف عند الطوارئ · التعامل مع البيانات · آلية التواصل — والدورة: Scope Definition → Authorization → Test Planning → Test Execution → Reporting → Remediation Validation — والجسد: صفر اختبارات منفذة (لا Scope ولا Authorization فعلي — صفر أدوات — §36) — والهيكل إطار حوكمة مستقبلي (Gate 5 — §37).

## الاعتماديات

[dast-specification.md](dast-specification.md) — D-111809 · [../security/incident-response-plan.md](../security/incident-response-plan.md) — D-111719 · قرار ADR-111817.

## معايير القبول

AC-19 (توثيق Penetration Testing Governance — بلا تنفيذ فعلي) — السبعة والأربع والخماسية بالحرفية.

## المراجع

- [security-validation-report-template.md](security-validation-report-template.md) — D-111825 · [../security/government-security-governance.md](../security/government-security-governance.md) — D-111723 · قرار ADR-111817.
