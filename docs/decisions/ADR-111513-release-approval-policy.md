# ADR-111513: سياسة اعتماد الإصدار (Release Approval Policy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111513 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) — **حالة §24 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.15 — ضمن 11.1 |

## السياق (Context)

§15.1 الأدوار السبعة والحرفية: **"الأدوار هنا مقترحة، ويجب مطابقتها مع الهيكل التنظيمي الفعلي"** — وشروط الإنتاج التسعة (§15.2) والإصدار الطارئ (§15.3) والحرفية الحاكمة: **"لا يجوز أن تتحول Emergency Release إلى مسار دائم لتجاوز الجودة"** — والجسد: صفر CODEOWNERS (فحص آلي — الأدوار غير مأسسة بعد) وصفر نشر.

## بيان المشكلة (Problem)

أي نموذج اعتماد يُعتمد بلا تخطي؟

## محددات القرار (Decision Drivers)

التوصية الحاكمة (Continuous Delivery — موافقة بشرية قبل Production — §3.3) · الشروط التسعة · الأدوار السبعة (مطابقة الهيكل) · حرفية الطوارئ · سلف الاستثناء الموثق.

## البدائل (Options)

1. **Continuous Deployment تلقائي** — مرفوض: التوصية الأولية حرفياً ("اعتماد Continuous Delivery كتصور مبدئي... Production Deployment خاضعاً لموافقة صريحة") — و"ليست افتراضاً مناسباً لكل نظام حكومي".
2. **Emergency مساراً دائماً** — مرفوض: الحرفية صريحة ("لا يجوز أن تتحول... لتجاوز الجودة").
3. **نشر بلا اعتماد** — مرفوض: CD-007 هدف معلن — وUncontrolled Deployment (§27).

## القرار المقترح (Proposed Decision)

سياسة **الاعتماد-البشري-الإلزامي**: Continuous Delivery نمطاً حاكماً (موافقة صريحة قبل Production) — والأدوار السبعة تُطابَق مع الهيكل الفعلي عند التأسيس (الحرفية) — والشروط التسعة قبل أي Production Deployment — والطارئ بسياسة مستقلة موثقة (الستة) بحد الحرفية (لا مسار دائم) — وAudit Trail شامل — التفصيل: [D-111511](../engineering/development-environment/cicd/deployment-approval-policy.md).

## العواقب (Consequences)

إيجابية: لا نشر غير مأذون — الطوارئ مضبوطة لا معلبة. سلبية: سرعة أقل للإنتاج — مقصود لنطاق حكومي.

## المخاطر (Risks)

Uncontrolled Deployment (§27) — "Deployment Approval" تعالج حرفياً.

## الأثر الأمني (Security Impact)

Security Reviewer وSecurity Findings بالشروط — بلا تخطي.

## الأثر التشغيلي (Operational Impact)

الأدوار تُؤسس مع الفريق — صفر CODEOWNERS موثق الآن.

## الأثر على الاختبار (Testing Impact)

الاختبارات الحرجة شرط ثالث — بلا اعتماد دونها.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §29). — التفصيل: [D-111511](../engineering/development-environment/cicd/deployment-approval-policy.md).
