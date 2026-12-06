# ADR-111611: اختيار أداة البنية ككود (IaC Tool Selection)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111611 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §28) — **حالة §23 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.16 — ضمن 11.1 |

## السياق (Context)

§14.3 الأدوات الخمسة (Terraform · OpenTofu · Pulumi · Ansible · Cloud-Native) والحرفية: **"هذه خيارات للتقييم وليست قرارات معتمدة"** — **والحرفية السلفية الحاكمة: "لا يتم إدخال Terraform أو OpenTofu في المشروع تلقائياً"** (ADR-111519 — لا flip) — **والجسد**: صفر IaC فعلي (صفر *.tf — فحص آلي — §27 حرفياً: "تثبيت Terraform أو OpenTofu" و"كتابة IaC Files" خارج النطاق).

## بيان المشكلة (Problem)

أي أداة IaC يُعتمد؟

## محددات القرار (Decision Drivers)

الحرفيتان (خيارات لا قرارات · لا إدخال تلقائي) · الأدوات الخمسة · الحوكمة (State Management · Approval Before Apply) · نمط "لا أداة لمجرد شهرة" السلفي · §27.

## البدائل (Options)

1. **Terraform فوراً** — مرفوض: الحرفيتان صريحتان ("خيارات للتقييم وليست قرارات معتمدة" + "لا يتم إدخال Terraform أو OpenTofu... تلقائياً") و§27.
2. **بلا IaC للأبد** — مرفوض: التعريف (§14.1 — "بدلاً من الاعتماد على إعدادها يدوياً فقط") والمنافع الثمانية — والنمو يحتاجها.
3. **أدوات متعددة فوراً** — مرفوض: بلا مقارنة محايدة — والتعقيد المبكر منعّ سلفاً.

## القرار المقترح (Proposed Decision)

تأجيل **الاختيار** بقرار معتمد بعد Hosting Strategy والحاجة الفعلية (Stage 3 — IaC Foundation — §29) — والخمسة مرشحون متساوون للتقييم (Terraform/OpenTofu نمط الإلزام الشائع وPulumi نمط البرمجة وAnsible نمط الإعداد) — والمعيار الحاكم "المتطلبات الفعلية لا الشهرة" (نمط السلف) — والتفصيل: [D-111609](../engineering/infrastructure/iac-architecture.md).

## العواقب (Consequences)

إيجابية: لا تضخيم — الاختيار مسند بالمتطلبات. سلبية: بلا IaC — الإدارة اليدوية المضبوطة مؤقتاً.

## المخاطر (Risks)

Over-Engineering (§26) — التأجيل تعالج.

## الأثر الأمني (Security Impact)

Policy Validation وSecret Protection شروط أي أداة — لا State بأسرار.

## الأثر التشغيلي (Operational Impact)

صفر أدوات — compose الحي كما هو.

## الأثر على الاختبار (Testing Impact)

Environment Consistency منفعة مستقبلية — الاختبارات الحية مستقلة.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §28). — التفصيل: [D-111609](../engineering/infrastructure/iac-architecture.md).
