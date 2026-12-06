# استراتيجية اختبار الرحلات — E2E Testing Strategy

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | استراتيجية E2E (D-111407 — §9) |
| **معرف الوثيقة** | MVB-PH11.1.14-D-111407 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.14 — ضمن 11.1 |

## الغرض

توثيق اختبار الرحلات الكاملة (§9) — **"من واجهة المستخدم إلى Backend وقاعدة البيانات"** — بجرد فعلي.

## النطاق

الرحلات الاثنتا عشرة · الاستراتيجية الخماسية · قاعدة التقييل.

## التفاصيل التقنية

### 1) الرحلات الحرجة (§9.2 — E2E-001..012)

User Registration · User Authentication · Organization Creation · Provider Onboarding · Product Submission · Product Review · Compliance Assessment · Change Request · Product Approval · Product Publishing · **Public Catalog Search** · **Product Withdrawal** — **توسعة صريحة للرحلات العشر السلفية** (D-111210 سلفاً — بتمايز حرفي موثق: إضافة 011/012) — **والحرفية: "هذه الرحلات تمثل سيناريوهات مرشحة للاختبار، ويجب مطابقتها مع النطاق الوظيفي المعتمد قبل التنفيذ"**.

### 2) استراتيجية التنفيذ (§9.3 — الخمسة)

Smoke E2E Tests · Critical Journey Tests · Regression E2E Tests · Cross-Browser Tests · Accessibility E2E Tests — **والحرفية الحاكمة: "لا يلزم تشغيل جميع اختبارات E2E الثقيلة مع كل تغيير إذا كان ذلك سيؤدي إلى إبطاء التطوير بصورة غير مبررة"** — **والتحديد الصريح: "لكن يجب تحديد الحالات التي تتطلب الاختبار الكامل، مثل التغييرات التي تؤثر على Authentication أو Authorization أو Workflows أو Publishing"** — متسقة مع Selective Execution (§19.2) وRisk-Based Selection (§16.3).

### 3) الجسد

tests/e2e README placeholder (جذر المستودع — فحص آلي — بلا اختبارات) وPlaywright غير مثبت (قرار ADR-111204 السلفي — §26: تنفيذ E2E محظور) — والرحلات مرجع التفعيل المستقبلي بالبروفايل E (D-111406).

## الاعتماديات

[e2e-testing-specification.md](../e2e-testing-specification.md) — D-111210 السلفي (العشر) · [../../../../../tests/e2e/](../../../../../tests/e2e/) — Placeholder الحي · قرار ADR-111404.

## معايير القبول

AC-07 (تحديد E2E Critical Journeys) — الاثنتا عشرة والخمسة وقاعدة التقييل بالحرفية.

## المراجع

- [ci-pipeline-architecture.md](ci-pipeline-architecture.md) — Stage 10 · [quality-gates-policy.md](quality-gates-policy.md) — QG-007 · قرار ADR-111404.
