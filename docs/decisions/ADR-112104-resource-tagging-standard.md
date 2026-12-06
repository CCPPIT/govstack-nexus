# ADR-112104: اعتماد معيار وسوم الموارد (Resource Tagging Standard)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-112104 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.21 — ضمن 11.1 |

## السياق (Context)

الوسوم التسعة (project..criticality) — **"يجب عدم وضع أسماء أو بيانات شخصية أو حكومية حساسة داخل Tags"** — والاتساق السلفي (سيادة البيانات — D-111720/D-112023 — لا flip) — والجسد: صفر وسوم و*.tf.

## بيان المشكلة (Problem Statement)

هل تُعتمد وسوم إلزامية قبل وجود موارد سحابية؟

## محددات القرار (Decision Drivers)

الحرفية (لا بيانات حساسة بالوسوم) · التسعة مدخلات التوزيع · صفر IaC (فحص آلي) · Gate 2.

## البدائل (Options Considered)

1. **وسوم حرة بلا معيار** — مرفوض: التوزيع يحتاج توحيداً (Coverage KPI).
2. **وسوم تحمل معرفات الحكومات** — مرفوض: "يجب عدم وضع أسماء أو بيانات شخصية أو حكومية حساسة داخل Tags" حرفياً.
3. **اعتماد المعيار توثيقياً** — مقبول: التسع قيم تشغيلية عامة.

## القرار (Decision) والمسوغة (Rationale)

اعتماد معيار الوسوم (التسعة وقواعد المحتوى) توثيقياً — وتطبيقه عند أول موارد معتمدة — التفصيل: [../finops/resource-tagging-standard.md](../finops/resource-tagging-standard.md).

## العواقب الأمنية (Security Consequences)

إيجابية: لا بيانات حساسة بالوسوم — تسريب محتمل منع. سلبية: بلا وسوم فعلية — Coverage توثيقي.

## العواقب التشغيلية (Operational Consequences)

صفر أعباء — لا IaC.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [../finops/resource-tagging-standard.md](../finops/resource-tagging-standard.md).
