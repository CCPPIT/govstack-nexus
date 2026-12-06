# ADR-112310: اعتماد معيار تدقيق الحاويات (Containerization Audit Standard)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-112310 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.23 — ضمن 11.1 |

## السياق (Context)

التحقق ×11 والخدمات ×7 — **"لا ينبغي إضافة خدمات اختيارية لمجرد وجودها في التصاميم السابقة"** — والجسد الحي: Dockerfiles ×2 وcompose ×1 — و"تثبيت Docker أو PostgreSQL" حرفياً خارج النطاق §32.

## بيان المشكلة (Problem Statement)

هل تُدقق الحاويات وتضاف خدمات؟

## محددات القرار (Decision Drivers)

الحرفية (لا خدمات لمجرد التصاميم) · خارج النطاق حرفياً · الجسد الحي · Gate 3 السلفي.

## البدائل (Options Considered)

1. **إضافة خدمات اختيارية** — مرفوض: "لا ينبغي إضافة خدمات اختيارية لمجرد وجودها في التصاميم السابقة" حرفياً.
2. **بناء الحاويات فوراً** — مرفوض: "تثبيت Docker أو PostgreSQL" حرفياً خارج النطاق §32.
3. **المعيار بالجسد الحي** — مقبول: Dockerfiles وcompose حيتان موثقتان.

## القرار (Decision) والمسوغة (Rationale)

اعتماد معيار تدقيق الحاويات توثيقياً — والخدمات الاختيارية بحاجة فعلية حرفياً — التفصيل: [../audits/containerization-audit.md](../audits/containerization-audit.md).

## العواقب الأمنية (Security Consequences)

إيجابية: لا خدمات تضخيم — Healthchecks حية فعلاً. سلبية: بلا daemon — البناء مؤجل.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — compose كما هو.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../audits/containerization-audit.md](../audits/containerization-audit.md).
