# ADR-111918: اعتماد مؤشرات عمليات الأمن (Security Operations KPIs)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111918 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.19 — ضمن 11.1 |

## السياق (Context)

المؤشرات الاثنا عشرية (MTTD · MTTA · MTTR "مع تحديد المقصود بدقة" ...) — **"يجب تحديد Baseline قبل وضع أهداف رقمية نهائية"** — والجسد: صفر قياسات تشغيلية.

## بيان المشكلة (Problem Statement)

هل تُعتمد مؤشرات بأهداف رقمية أم يؤجل التقييم؟

## محددات القرار (Decision Drivers)

الحرفية (Baseline أولاً) · الاتساق السلفي ("لا توضع أهداف رقمية نهائية قبل وجود Baseline وقياس فعلي" — D-111824 — لا flip) · المقصود الدقيق لMTTR.

## البدائل (Options Considered)

1. **أهداف رقمية فورية (MTTD < 15 دقيقة)** — مرفوض: "يجب تحديد Baseline قبل وضع أهداف رقمية نهائية" حرفياً.
2. **إهمال القياس** — مرفوض: التحسين المستمر (SOC-014) يتطلب قياساً.
3. **اعتماد المؤشرات تعريفاً وتأجيل الأهداف** — مقبول: التعريفات دقيقة والأهداف بعد Baseline.

## القرار (Decision) والمسوغة (Rationale)

اعتماد المؤشرات الاثنا عشرية بتعريفات دقيقة (ومقصد MTTR محدد) — والأهداف الرقمية بعد Baseline فعلي — التفصيل: [../security-operations/security-operations-kpi-catalog.md](../security-operations/security-operations-kpi-catalog.md).

## العواقب الأمنية (Security Consequences)

إيجابية: قياس صادق بلا أرقام استباقية. سلبية: صفر Baseline تشغيلي.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — لا قياس فعلي.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../security-operations/security-operations-kpi-catalog.md](../security-operations/security-operations-kpi-catalog.md).
