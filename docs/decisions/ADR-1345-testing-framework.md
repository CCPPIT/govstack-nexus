# ADR-1345: إطار الاختبار للواجهة (Testing Framework)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1345 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) — **حالة §20 الحرفية: Pending** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.3 — ضمن 11.1 |

## السياق (Context)

§15.1 الطبقات الست و§15.2 المرشحة الأربع (Vitest · React Testing Library · Playwright · Accessibility Tools) — **"يجب تحديد الأدوات النهائية بعد مراجعة التوافق مع Next.js وإعدادات المشروع"** — **والقائم**: vitest فعلي (22 اختباراً: 7+6+9) عبر turbo — RTL وPlaywright غير مثبتتين.

## بيان المشكلة (Problem)

أي إطار للمكونات وE2E يُعتمد وكيف يلائم FSD والبوابات؟

## محددات القرار (Decision Drivers)

vitest القائم · مراجعة التوافق الحرفية · §24 (لا تثبيت) · السيناريوهات "مستهدفة لا دليل وجود" (§15.3).

## البدائل (Alternatives)

1. **Jest بدل vitest** — مرفوض: استبدال قائم حي بلا حاجة.
2. **Cypress للـE2E** — مرفوض مؤقتاً: خارج المرشحين §4 — وتقييم Playwright أولى بالتوافق.
3. **تثبيت RTL+Playwright الآن** — مرفوض: §24 — تصعد بقرار طبقتي Component/E2E.

## القرار المقترح (Proposed Decision)

vitest إطار الوحدة والمكونات المعمول به (قائم) — React Testing Library عند اعتماد طبقة Component — Playwright عند اعتماد E2E (tests/e2e المعلنة) بعد "مراجعة التوافق مع Next.js وإعدادات المشروع" حرفياً — والسيناريوهات الأحد عشر خريطة الأغطية المستقبلية — التفصيل: [FE-013](../engineering/development-environment/frontend/testing-environment-specification.md).

## العواقب (Consequences)

إيجابية: أساس حي (22) بلا استبدال. سلبية: E2E وAccessibility فجوتان بقراريهما.

## المخاطر (Risks)

Slow Build Process (Medium) — turbo cache والتنظيم الطبقي يعالجان.

## الأثر الأمني (Security Impact)

اختبار API Failure States يمنع أسلوب الأخطاء الكاشفة.

## الأثر التشغيلي (Operational Impact)

بوابة tests الإلزامية بCI تمدد بقرار الطبقات.

## الأثر على الاختبار (Testing Impact)

هذا القرار هو البنية — الطبقات الست خريطة السقف.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §25). — التفصيل: [FE-013](../engineering/development-environment/frontend/testing-environment-specification.md).
