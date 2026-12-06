# مواصفات الاختبار الديناميكي — DAST Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفات DAST (D-111809 — §13) |
| **معرف الوثيقة** | MVB-PH11.1.18-D-111809 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.18 — ضمن 11.1 |

## الغرض

توثيق اختبار التطبيق أثناء التشغيل (§13) — والحرفية الحاكمة: **"يجب تشغيل الاختبارات على بيئة مخصصة ومصرح بها، وليس على أنظمة إنتاج حكومية أو خارجية دون موافقة مكتوبة"** — بجرد فعلي.

## النطاق

نطاق الفحص التسعي · المرشحون الأربعة · الحرفية.

## التفاصيل التقنية

### 1) نطاق الفحص (§13 — التسعي)

Public Portal · Provider Portal · Reviewer Portal · Administrator Portal · Authentication Endpoints · Public APIs · Protected APIs · File Upload Endpoints · Webhook Endpoints — **والجسد**: صفر بوابات منشورة فعلياً (لا نشر — §27 سلفاً — والنقاط التصورية بالمخططات — D-111805 — فحص آلي).

### 2) المرشحون والحرفية الحاكمة

OWASP ZAP · Burp Suite · Nuclei (**"ضمن نطاقات مصرح بها وبقوالب مراجعة"**) · API-focused DAST tools — **"يجب تشغيل الاختبارات على بيئة مخصصة ومصرح بها، وليس على أنظمة إنتاج حكومية أو خارجية دون موافقة مكتوبة"** — متسقة حرفياً مع §36 ("فحص مواقع حكومية أو أنظمة خارجية" و"اختبار أنظمة إنتاج دون موافقة مكتوبة" و"إجراء Penetration Testing فعلي" كلها خارج النطاق حرفياً — لا flip) وSafe Testing (§3.6 — D-111801) — والأولوية البيئية (§23.2 — Isolated Security Lab أولاً — D-111819).

## الاعتماديات

[penetration-testing-governance.md](penetration-testing-governance.md) — D-111819 · [api-security-test-specification.md](api-security-test-specification.md) — D-111811 · قرار ADR-111807.

## معايير القبول

AC-10 (توثيق DAST Requirements) — التسعي والمرشحون بالحرفية.

## المراجع

- [sast-specification.md](sast-specification.md) — D-111808 · [fuzz-testing-specification.md](fuzz-testing-specification.md) — D-111820 · قرار ADR-111807.
