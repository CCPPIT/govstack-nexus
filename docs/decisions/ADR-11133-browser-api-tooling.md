# ADR-11133: أدوات المتصفح وواجهات API (Browser & API Tooling)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11133 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.2 — ضمن 11.1 |

## السياق (Context)

§14 حرفياً: المتصفح بقدراته الخمس (Chromium-based · Developer Tools · Responsive · Accessibility · Network Inspection) وأدوات API المرشحة الأربع (**Bruno · Postman · curl · HTTPie**) — و**"إدارة API Tokens وعدم وضع Credentials داخل Collections مشتركة دون حماية"**.

## بيان المشكلة (Problem)

أي أدوات فحص تُعتمد وكيف تُحكم أسرارها؟

## محددات القرار (Decision Drivers)

حرفية Credentials المشتركة · صفر أسرار بالمستودع (متوافق §7.4) · §23 · Browser Required §6.1 (اعتماد صريح مستقبلي).

## البدائل (Alternatives)

1. **Postman السحابي افتراضياً** — مرفوض مؤقتاً: Collections المشتركة تخالف الحرفية ما لم تحمَ.
2. **اعتماد الأربع جميعاً** — مرفوض: تكرار أدوات بلا حاجة (Simplicity First).
3. **لا أدوات نهائياً** — مرفوض: Browser Required — وcurl متاح عالمياً.

## القرار المقترح (Proposed Decision)

الاعتماد **معلق بمعاييره**: المتصفح Chromium-based يُعتمد بقرار صريح — وأداة API الوحيدة تُختار (الأرجح Bruno لتوافق Collections-كملفات مع Configuration as Code، وcurl مكملاً سكربتياً) — والمتغيرات الحساسة خارج Git دائماً — التفصيل: [WSA-012](../engineering/development-environment/workstation/browser-api-tooling-specification.md).

## العواقب (Consequences)

إيجابية: فحص واجهات موحد لاحقاً بأدوات مُحكمة. سلبية: بلا اعتماد الآن — curl البدائي متاح للفحص اليدوي.

## المخاطر (Risks)

Token داخل Collection مشتركة — الحرفية والقاعدة البنيوية يمنعان.

## الأثر الأمني (Security Impact)

إدارة Tokens خارج Git + Workspace Trust — حرفياً §14/§7.4.

## الأثر التشغيلي (Operational Impact)

Network Inspection يدعم تتبع /api/v1/ ضد العقد.

## الأثر على الاختبار (Testing Impact)

ربط مستقبلي بقرار E2E (Playwright/المتصفح المختار).

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §24). — التفصيل: [WSA-012](../engineering/development-environment/workstation/browser-api-tooling-specification.md).
