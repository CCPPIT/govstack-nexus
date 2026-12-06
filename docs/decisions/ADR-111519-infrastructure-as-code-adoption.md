# ADR-111519: تبنّي البنية ككود (Infrastructure as Code Adoption)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111519 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) — **حالة §24 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.15 — ضمن 11.1 |

## السياق (Context)

§22.1: **"Infrastructure as Code (IaC) هي إدارة البنية التحتية باستخدام ملفات تعريفية قابلة للإصدار والمراجعة بدلاً من الاعتماد الكامل على التغييرات اليدوية"** — والنطاق المحتمل الثماني والحوكمة الثمانية (§22.3) — **والحرفية الحاكمة: "لا يتم إدخال Terraform أو OpenTofu في المشروع تلقائياً. يجب أولاً اعتماد Hosting Strategy وتحديد الحاجة الفعلية إلى IaC"** — والجسد: compose الحي (سلف CON — نمط تعريف بنيوي بسيط قائم) و**صفر Terraform/OpenTofu** (فحص آلي — §28: تنفيذ IaC محظور).

## بيان المشكلة (Problem)

متى وكيف يُتبنى IaC بلا تضخيم؟

## محددات القرار (Decision Drivers)

الحرفية (لا إدخال تلقائي — Hosting Strategy أولاً) · النطاق الثماني · الحوكمة الثمانية (State · Plan Review · Drift) · الجسد (compose الحي وصفر Terraform) · Over-Engineered CI/CD (§27).

## البدائل (Options)

1. **Terraform/OpenTofu فوراً** — مرفوض: الحرفية صريحة ("لا يتم إدخال... تلقائياً. يجب أولاً اعتماد Hosting Strategy") — و§28.
2. **إدارة يدوية دائمة** — مرفوض: التعريف صريح ("بدلاً من الاعتماد الكامل على التغييرات اليدوية") — والنمو يحتاجها.
3. **IaC بلا حوكمة** — مرفوض: الثمانية (State Management · Plan Review · Drift Detection) إطار الإدارة — لا IaC بلا حوكمة.

## القرار المقترح (Proposed Decision)

تبني **IaC-المؤجل-المحكوم**: لا Terraform/OpenTofu الآن (الحرفية) — والتبني بقرار معتمد بعد Hosting Strategy والحاجة الفعلية (Stage 5 — §30) — والنطاق الثماني إطار ما تديره — والحوكمة الثمانية قيود التشغيل (Plan Review · Least Privilege · Drift Detection · Recovery) — وcompose الحي نمط التبسيط المعتمد — التفصيل: [D-111517](../engineering/development-environment/cicd/iac-assessment.md).

## العواقب (Consequences)

إيجابية: لا تعقيد بنية مبكر — التبني عند الحاجة الموثقة. سلبية: بلا IaC — الإدارة اليدوية المضبوطة مؤقتاً.

## المخاطر (Risks)

Over-Engineered CI/CD (§27) — "Progressive Adoption" تعالج حرفياً.

## الأثر الأمني (Security Impact)

Secret Protection وLeast Privilege بالحوكمة الثمانية — لا State بأسرار.

## الأثر التشغيلي (Operational Impact)

compose الحي كما هو — أي IaC بقرار معتمد مستقبلاً.

## الأثر على الاختبار (Testing Impact)

Drift Detection يحمي بيئات الاختبار من الانحراف — اتساق CFG-013.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §29). — التفصيل: [D-111517](../engineering/development-environment/cicd/iac-assessment.md).
