# ADR-112005: تأجيل سياسة RPO (RPO Policy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-112005 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.20 — ضمن 11.1 |

## السياق (Context)

طبقات RPO الخمسية (Tier 0 Near-zero → Tier 4 Up to 48 hours) — **"القيم النهائية تحتاج إلى BIA وتحليل التكلفة والقدرات التقنية"** — **"RTO and RPO must be business-driven, not arbitrarily selected"** — والاتساق السلفي (D-111615 — لا flip).

## بيان المشكلة (Problem Statement)

هل تُعتمد قيم RPO نهائية أم تؤجل؟

## محددات القرار (Decision Drivers)

الحرفيات (BIA والتكلفة والقدرات · business-driven) · الجسد (لا نسخ فعلية — RPO غير قابل للتحقق أصلاً) · Gate 2.

## البدائل (Options Considered)

1. **اعتماد RPO 15 دقيقة فوراً** — مرفوض: "القيم النهائية تحتاج إلى BIA وتحليل التكلفة والقدرات التقنية" حرفياً.
2. **إهمال RPO** — مرفوض: "Excessive Data Loss" خطر معلن (R-112004).
3. **اعتماد المنهجية وتأجيل القيم** — مقبول: القيم بعد النسخ الفعلية وBIA.

## القرار (Decision) والمسوغة (Rationale)

اعتماد منهجية RPO (الطبقات الخمسية والفرق عن RTO) توثيقياً — والقيم بعد نسخ فعلية قابلة للقياس وGate 2 — التفصيل: [../resilience/rto-rpo-requirements-matrix.md](../resilience/rto-rpo-requirements-matrix.md).

## العواقب الأمنية (Security Consequences)

إيجابية: فقدان البيانات المستهدف مسند لا مفترض. سلبية: بلا نسخ — لا RPO قابل للتحقق.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — لا نسخ احتياطية فعلية.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../resilience/rto-rpo-requirements-matrix.md](../resilience/rto-rpo-requirements-matrix.md).
