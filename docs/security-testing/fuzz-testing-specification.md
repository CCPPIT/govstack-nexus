# مواصفات اختبار الفوضوي — Fuzz Testing Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | اختبار الفوضوي (D-111820 — §24) |
| **معرف الوثيقة** | MVB-PH11.1.18-D-111820 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.18 — ضمن 11.1 |

## الغرض

توثيق إدخال بيانات غير متوقعة أو مشوهة لاختبار المتانة (§24) — بجرد فعلي.

## النطاق

الأهداف الأربعة · المجالات الستة · المرشحون الثلاثة.

## التفاصيل التقنية

### 1) الأهداف والمجالات (§24 — الأربع والستة)

الهدف: إدخال بيانات غير متوقعة أو مشوهة لاختبار المتانة واكتشاف الأعطال غير المقبولة — والمجالات: API Request Bodies · File Upload Content · Webhook Payloads · Authentication Flows · Query Parameters · JSON Structure Edge Cases — والمرشحون: RESTler (**"بحسب المواءمة"**) · Schemathesis · ZAP Fuzzing Features — **والجسد الحي**: العقود الحية هدف Fuzzing قائم فعلاً (api-v1.yaml — Schemathesis Contract-Fuzzing نمطاً — سلاسل D-111405 — لا flip) — والصفر الأدواتي (§36) — والسيناريو (ST-013 Malformed webhook payload → Rejected — "مقترحة").

### 2) الحرفية والاتساق

الأعطال غير المقبولة (crashes · unhandled exceptions · information leaks) ترتبط بمخاطر Backend (Insecure Deserialization — D-111808) وError Handling (API-SEC-009 — D-111811) — والاختبار المضبوط بالتصريح (§3.6 — Safe Testing — لا flip).

## الاعتماديات

[api-security-test-specification.md](api-security-test-specification.md) — D-111811 · [../engineering/development-environment/testing/api-contract-testing-specification.md](../engineering/development-environment/testing/api-contract-testing-specification.md) — العقود · قرار ADR-111818.

## معايير القبول

AC-20 (توثيق Fuzz Testing Requirements) — الأهداف والمجالات والمرشحون بالجرد.

## المراجع

- [ai-security-test-specification.md](ai-security-test-specification.md) — D-111821 · [dast-specification.md](dast-specification.md) — D-111809 · قرار ADR-111818.
