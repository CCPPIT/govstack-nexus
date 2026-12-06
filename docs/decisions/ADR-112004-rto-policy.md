# ADR-112004: تأجيل سياسة RTO (RTO Policy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-112004 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.20 — ضمن 11.1 |

## السياق (Context)

طبقات RTO الخمسية (Tier 0 Near-zero → Tier 4 More than 24 hours) — **"هذه أهداف تصميمية توضيحية وليست SLA معتمدة"** — **"RTO and RPO must be business-driven, not arbitrarily selected"** — والاتساق السلفي ("لا يتم تحديد قيم نهائية دون تحليل أهمية الخدمات والبيانات وتكلفة الاستعادة ومتطلبات العملاء الحكوميين" — D-111615 — لا flip).

## بيان المشكلة (Problem Statement)

هل تُعتمد قيم RTO نهائية أم تؤجل للـBIA؟

## محددات القرار (Decision Drivers)

الحرفيات (ليست SLA · business-driven) · الاتساق السلفي الحرفي · Gate 2 (RTO/RPO Approval — من أصحاب الأعمال).

## البدائل (Options Considered)

1. **اعتماد قيم فورية (Tier 1 لكل الخدمات)** — مرفوض: "business-driven, not arbitrarily selected" حرفياً.
2. **إهمال الطبقات** — مرفوض: المنهجية مطلوبة لتصميم الحلول.
3. **اعتماد المنهجية وتأجيل القيم** — مقبول: الطبقات إطار تقييمي والقيم بعد Gate 2.

## القرار (Decision) والمسوغة (Rationale)

اعتماد منهجية RTO (الطبقات الخمسية) توثيقياً — وتأجيل أي قيم نهائية بعد BIA المعتمد وGate 2 — التفصيل: [../resilience/rto-rpo-requirements-matrix.md](../resilience/rto-rpo-requirements-matrix.md).

## العواقب الأمنية (Security Consequences)

إيجابية: أهداف استعادة مسندة بأعمال لا اعتباط. سلبية: RTO/RPO: PENDING BUSINESS APPROVAL — بلا SLA.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — لا التزامات زمنية.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../resilience/rto-rpo-requirements-matrix.md](../resilience/rto-rpo-requirements-matrix.md).
