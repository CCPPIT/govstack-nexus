# ADR-112016: تأجيل هندسة التحويل والعودة (Failover and Failback)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-112016 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.20 — ضمن 11.1 |

## السياق (Context)

شروط Failover الثمانية وشروط Failback الستة ونموذج الحالات — **"يجب ألا يحدث تلقائياً دون التحقق من"** المكونات الستة — والاعتماد بالحالات التصعيدية (FAILOVER_APPROVED · FAILBACK_APPROVED) — والاتساق السلفي ("كل إجراء يجب أن يكون مصرحاً به" — D-111912 — لا flip).

## بيان المشكلة (Problem Statement)

هل يُفعّل التحويل والعودة آلياً أم يؤجل بالاعتماد؟

## محددات القرار (Decision Drivers)

الحرفية (لا تلقائية بلا تحقق) · خارج النطاق ("تنفيذ Failover" و"تنفيذ Failback" و"تغيير DNS" — §31 حرفياً) · لا بيئة بديلة أصلاً · Gate 6.

## البدائل (Options Considered)

1. **Failover آلي فوري** — مرفوض: "يجب ألا يحدث تلقائياً دون التحقق" حرفياً و"تنفيذ Failover" خارج النطاق.
2. **Failback تلقائي بعد الإصلاح** — مرفوض: الستة شروط تحقق إلزامية حرفياً.
3. **اعتماد الإجراءات والحالات توثيقياً** — مقبول: الاعتماد بشري والتنفيذ بعد بيئة معتمدة.

## القرار (Decision) والمسوغة (Rationale)

اعتماد إجراءات Failover وFailback بالنموذج الثماني توثيقياً — والتحويل والعودة مشروطان بالاعتماد والتحقق الستة — والتنفيذ بعد Gate 6 — التفصيل: [../resilience/failover-failback-procedures.md](../resilience/failover-failback-procedures.md).

## العواقب الأمنية (Security Consequences)

إيجابية: لا تحويل يعود بسلامة غير متحققة. سلبية: بلا تحويل فعلي — التوافر اليدوي فقط.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — لا تحويل ولا DNS — الفحص الآلي يثبت الصفر.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../resilience/failover-failback-procedures.md](../resilience/failover-failback-procedures.md).
