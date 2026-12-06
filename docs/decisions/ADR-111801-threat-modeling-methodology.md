# ADR-111801: اعتماد منهجية نمذجة التهديدات (Threat Modeling Methodology)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111801 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.18 — ضمن 11.1 |

## السياق (Context)

دورة النمذجة التسعية وأهدافها الثمانية (System Understanding → Asset Identification → Architecture Decomposition → Trust Boundary Analysis → Threat Identification → Risk Assessment → Mitigation Design → Security Test Design → Validation and Review) — **"يجب تحديد البيانات الحساسة التي تعبر كل حد ثقة، وكيفية المصادقة عليها وحمايتها"** — **والجسد الحي**: الأصول العشرية AST-001..010 (Critical ×4) والحدود السبعة — بالتوثيق لا بالتشغيل.

## بيان المشكلة (Problem Statement)

هل تُعتمد دورة منهجية للنمذجة أم نمذجة مخصصة لكل وثيقة؟

## محددات القرار (Decision Drivers)

الحرفية ("يجب أن يربط كل مسار تهديداً بضابط أمني واختبار يثبت فعاليته") · الأصول الحساسة الحية · الحدود السبعة · Threat Modeling: NOT PERFORMED (بلا تنفيذ).

## البدائل (Options Considered)

1. **نمذجة مخصصة لكل مرحلة** — مرفوض: بلا منهجية موحدة يفقد التغطية الاتساق وتتكرر الفجوات.
2. **أداة نمذجة خارجية فوراً** — مرفوض: صفر أدوات مثبتة (§36) والنمذجة توثيقية بلا تشغيل.
3. **اعتماد الدورة التسعية كإطار توثيقي** — مقبول: تتكامل مع STRIDE وAttack Trees وسجل المخاطر.

## القرار (Decision) والمسوغة (Rationale)

اعتماد الدورة التسعية كإطار منهجي موحد للنمذجة عبر وثائق 11.1.18 — والمنهجية توثيقية ("هذا الهيكل مقترح للتوثيق والتنظيم، ولا يعني إنشاء الملفات أو تشغيل الأدوات") — التفصيل: [../security-testing/system-threat-model.md](../security-testing/system-threat-model.md).

## العواقب الأمنية (Security Consequences)

إيجابية: التغطية موحدة وقابلة للمراجعة (Gate 2 — Threat Modeling Review). سلبية: بلا نمذجة منفذة فعلياً — NOT PERFORMED معلنة.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء تشغيلية — الأداة والتنفيذ بعد التصريح والاعتماد.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../security-testing/system-threat-model.md](../security-testing/system-threat-model.md).
