# ADR-111917: تأجيل اعتماد استراتيجية اللوحات (Security Dashboard Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111917 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.19 — ضمن 11.1 |

## السياق (Context)

اللوحات الأربعة وحرفية العزل — **"بحيث لا تستطيع جهة الاطلاع على بيانات أو حوادث جهة أخرى"** — **"إنشاء لوحات مراقبة تشغيلية فعلية" خارج النطاق (§30 حرفياً)** — والجسد: صفر لوحات منشأة وصفر Grafana مثبتة.

## بيان المشكلة (Problem Statement)

هل تُبنى لوحات مراقبة الآن أم يؤجل التصميم؟

## محددات القرار (Decision Drivers)

خارج النطاق (لوحات فعلية) · اللوحات الأربعة · حرفية العزل الحكومي · لا بيانات تشغيلية أصلاً (صفر Collectors).

## البدائل (Options Considered)

1. **نشر Grafana ولوحات فوراً** — مرفوض: "إنشاء لوحات مراقبة تشغيلية فعلية" حرفياً خارج النطاق.
2. **إهمال اللوحات كلياً** — مرفوض: فهم الوضع الأمني متطلب معلن (Executive وSOC).
3. **توثيق التصميم وتأجيل البناء** — مقبول: اللوحات جاهزة التصميم عند توفر البيانات.

## القرار (Decision) والمسوغة (Rationale)

توثيق تصميم اللوحات الأربعة بمحتواها — وتأجيل أي بناء بعد توفر مصادر البيانات (Gate 3 وGate 7) — والعرض الحكومي المنفصل مشروط باعتماد Multi-Tenancy (سلف D-111720 — لا flip) — التفصيل: [../security-operations/security-dashboard-specification.md](../security-operations/security-dashboard-specification.md).

## العواقب الأمنية (Security Consequences)

إيجابية: تصميم محكم بعزل الجهات قبل البناء. سلبية: بلا رؤية تشغيلية فعلية.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — لا لوحات — الفحص الآلي يثبت الصفر.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../security-operations/security-dashboard-specification.md](../security-operations/security-dashboard-specification.md).
