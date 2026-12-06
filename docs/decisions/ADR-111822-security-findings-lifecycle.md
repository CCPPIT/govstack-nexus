# ADR-111822: اعتماد دورة حياة النتائج الأمنية (Security Findings Lifecycle)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111822 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.18 — ضمن 11.1 |

## السياق (Context)

الدورة الستية (Detection → Triage → Assignment → Remediation Planning → Fix Implementation → Verification and Closure) والحالات الخمسة (Open · Under Review · Accepted Risk · Fixed · Verified Closed) — **"يجب أن يكون لكل Finding حالة واضحة ولا يجوز ترك النتائج بلا حالة أو بلا مالك"** — **والجسد الحي**: السجل فارغ — والاتساق السلفي (Fix → Verify → Evidence — D-111413 · الاستثناءات D-111720).

## بيان المشكلة (Problem Statement)

هل تُدار النتائج بدورة موحدة أم حسب الأداة؟

## محددات القرار (Decision Drivers)

الحرفيتان (الحالة الواضحة · القبول المحكوم) · الدورة الستية · الاتساق السلفي (الأدلة المطلوبة) · Findings Lifecycle §27.3.

## البدائل (Options Considered)

1. **كل أداة بدورة خاصة** — مرفوض: يكسر التوحيد والتتبع بالمقاييس (Finding Aging — D-111824).
2. **حالات بلا مالك إلزامي** — مرفوض: الحرفية الحرفية تمنعه ("بلا حالة أو بلا مالك").
3. **الدورة الستية والحالات الخمس موحدة** — مقبول: تتكامل مع الإغلاق المتحقق السلفي.

## القرار (Decision) والمسوغة (Rationale)

اعتماد الدورة الستية والحالات الخمس لكل Finding من كل الأدوات — والحالات الثلاث الأولى تلتفت دورة الإصلاح السلفية (Fix → Verify → Evidence) — التفصيل: [../security-testing/vulnerability-findings-register.md](../security-testing/vulnerability-findings-register.md).

## العواقب الأمنية (Security Consequences)

إيجابية: لا نتيجة تضيع بلا مالك أو حالة. سلبية: بلا نتائج — الدورة توثيقية حتى أول مسح معتمد.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — السجل الفارغ يفحصه الآلي.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../security-testing/vulnerability-findings-register.md](../security-testing/vulnerability-findings-register.md).
