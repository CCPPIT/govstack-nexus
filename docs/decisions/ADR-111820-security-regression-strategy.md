# ADR-111820: اعتماد استراتيجية الأمن الرجعي (Security Regression Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111820 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.18 — ضمن 11.1 |

## السياق (Context)

الآلية الخماسية — **"الاختبار الأمني ليس حدثاً لمرة واحدة؛ يجب إعادة تشغيل الاختبارات المرتبطة بعد كل إصلاح أو تغيير ذي صلة"** — **والجسد الحي**: سجل النتائج فارغ منشأً والاختبارات الحية 22 نمطاً رجعية والبطارية 46 — والاتساق السلفي (الإصلاح والتحقق D-111413 · Security Regression بالضوابط العشرة D-111414).

## بيان المشكلة (Problem Statement)

هل تُعتمد آلية رجعية قبل وجود نتائج؟

## محددات القرار (Decision Drivers)

الحرفية الحاكمة (ليست حدثاً لمرة واحدة) · الآلية الخماسية · السجل الفارغ · الاتساق السلفي.

## البدائل (Options Considered)

1. **تأجيل الآلية حتى أول Finding** — مرفوض: الحرفية الحرفية تلزم الآلية مسبقاً ("يجب إعادة تشغيل").
2. **جدولة Regression بci.yml** — مرفوض: تعديل CI خارج النطاق.
3. **اعتماد الآلية فوق السجل والاختبارات الحية** — مقبول: الربط بالID والخطورة جاهز بالسجل.

## القرار (Decision) والمسوغة (Rationale)

اعتماد الآلية الخماسية توثيقياً — وربطها بالسجل (Findings ID والخطورة واللاحقة) والجدولة المستقبلية بمواءمة التزامات CI الحية — التفصيل: [../security-testing/security-regression-test-strategy.md](../security-testing/security-regression-test-strategy.md).

## العواقب الأمنية (Security Consequences)

إيجابية: لا إصلاح مستقبلي بلا إعادة تحقق. سلبية: بلا اختبارات أمنية منفذة حالياً — الحية نمطاً.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — الاختبارات الحية 22 كما هي — الفحص الآلي مستمر.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../security-testing/security-regression-test-strategy.md](../security-testing/security-regression-test-strategy.md).
