# ADR-111902: تأجيل قرار نموذج SOC (Internal vs Managed SOC)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111902 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.19 — ضمن 11.1 |

## السياق (Context)

النماذج الأربعة (Internal SOC · Managed SOC · Hybrid SOC · Cloud-Native SOC) — **"لا يعني اعتماد هذه المرحلة إنشاء مركز SOC فعلي؛ بل تصميم المتطلبات اللازمة له"** — والجسد: صفر SOC وأدوار متاحة محدودة (فريق صغير — D-111914) — والسيادة الحكومية ("مكان استضافة البيانات ومتطلبات سيادة البيانات الحكومية" — D-111906).

## بيان المشكلة (Problem Statement)

أي نموذج SOC يُعتمد: داخلي أم مُدار أم هجين؟

## محددات القرار (Decision Drivers)

الحرفية (لا SOC فعلي) · الأدوار العشرة (D-111914) · السيادة الحكومية · التكلفة والقدرات التشغيلية.

## البدائل (Options Considered)

1. **Internal SOC فوراً** — مرفوض: "إنشاء SOC فعلي" حرفياً خارج النطاق (§30).
2. **Managed SOC بلا تقييم** — مرفوض: قرار الأدوات والنماذج "بحسب التكلفة والقدرات والسيادة" — بحاجة تقييم معتمد.
3. **تأجيل القرار بتقييم النماذج الأربعة** — مقبول: التصميم يوثق المتطلبات ويتأجل النموذج (بوابة Gate 3).

## القرار (Decision) والمسوغة (Rationale)

توثيق النماذج الأربعة ومعاييرها وتأجيل الاختيار بقرار معتمد بعد تقييم القدرات والسيادة — التفصيل: [../security-operations/security-monitoring-specification.md](../security-operations/security-monitoring-specification.md).

## العواقب الأمنية (Security Consequences)

إيجابية: الاختيار مسند بالقدرات الفعلية والسيادة الحكومية. سلبية: بلا مراقبة فعلية — NOT DEPLOYED معلنة.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — لا إنشاء SOC — الفحص الآلي يثبت الصفر.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../security-operations/security-monitoring-specification.md](../security-operations/security-monitoring-specification.md).
