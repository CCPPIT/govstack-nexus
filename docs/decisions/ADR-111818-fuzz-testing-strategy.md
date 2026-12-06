# ADR-111818: اعتماد استراتيجية اختبار الفوضوي (Fuzz Testing Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111818 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.18 — ضمن 11.1 |

## السياق (Context)

الأهداف الأربعة والمجالات الستة والمرشحون الثلاثة (RESTler · Schemathesis · ZAP Fuzzing) — **والجسد الحي**: العقود الحية (api-v1.yaml) هدف Schemathesis قائم فعلاً بنمطاً (سلاسل D-111405) — وصفر أدوات مثبتة — وST-013 (Malformed webhook → Rejected).

## بيان المشكلة (Problem Statement)

هل يُعتمد Fuzzing على العقود الحية أم يؤجل؟

## محددات القرار (Decision Drivers)

المجالات الستة · العقود الحية · خارج النطاق (تثبيت أدوات) · الحرفية (الاختبار المضبوط — §3.6).

## البدائل (Options Considered)

1. **تشغيل Schemathesis على العقد فوراً** — مرفوض: تثبيت أدوات خارج النطاق وبيئة الاختبار المعتمدة غير متوفرة.
2. **إهمال Fuzzing كلياً** — مرفوض: المتانة (crashes · unhandled exceptions) مجال مطلوب بالفئات.
3. **اعتماد الاستراتيجية فوق العقود** — مقبول: العقود الحية هدف جاهز عند الاعتماد.

## القرار (Decision) والمسوغة (Rationale)

اعتماد الاستراتيجية توثيقياً فوق العقود الحية — والمرشحون الثلاثة موثقون ("بحسب المواءمة" و"بحسب نطاق الاختبارات") — التفصيل: [../security-testing/fuzz-testing-specification.md](../security-testing/fuzz-testing-specification.md).

## العواقب الأمنية (Security Consequences)

إيجابية: هدف Fuzzing جاهز فعلاً (العقود). سلبية: بلا تنفيذ — لا نتائج فعلية.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — العقود الحية كما هي.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../security-testing/fuzz-testing-specification.md](../security-testing/fuzz-testing-specification.md).
