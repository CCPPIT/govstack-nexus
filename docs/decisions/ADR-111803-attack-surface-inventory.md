# ADR-111803: سجل سطح الهجوم وثيقة حية (Attack Surface Inventory)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111803 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.18 — ضمن 11.1 |

## السياق (Context)

الفئات العشرية وحقول السجل الحادية عشرية وتقليل السطح السباعي — **"فصل Administrative Interfaces عن Public Interfaces"** — **والجسد الحي**: سطح الهجوم الفعلي محدود (ci.yml وحيد · compose محلي بخمس خدمات · لا نشر عام).

## بيان المشكلة (Problem Statement)

هل يُدار سطح الهجوم بسجل حي أم بجرد نقطة الزمن؟

## محددات القرار (Decision Drivers)

الفئات العشرية (AI ضمنها) · الحرفية (تقليل السطح) · Gate 2 · الجسد الحي المحدود.

## البدائل (Options Considered)

1. **جرد لمرة واحدة** — مرفوض: يتقادم فوراً ويكسر العشرية الحية (AI عند أول تكامل).
2. **أداة إدارة سطح هجوم خارجية** — مرفوض: صفر أدوات مثبتة (§36) والسجل توثيقي.
3. **سجل حي بالحقول الحادية عشرية** — مقبول: يتكامل مع DFD والسيناريوهات والبوابة.

## القرار (Decision) والمسوغة (Rationale)

اعتماد سجل سطح الهجوم وثيقة حية محدثة عند كل تغيير معماري — والحقول الحادية عشرية إلزامية لكل نقطة دخول — التفصيل: [../security-testing/attack-surface-inventory.md](../security-testing/attack-surface-inventory.md).

## العواقب الأمنية (Security Consequences)

إيجابية: تغطية النقاط قابلة للقياس (Attack Surface Coverage — D-111824). سلبية: بلا جرد آلي منفذ — التوثيق يدوي موثق.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — السجل يُحدّث بالتوثيق عند التغييرات.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../security-testing/attack-surface-inventory.md](../security-testing/attack-surface-inventory.md).
