# ADR-11220: سياسة امتثال التراخيص (License Compliance Policy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11220 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) — **حالة §22 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.10 — ضمن 11.1 |

## السياق (Context)

§12.1 الفئات التسع والحرفية: **"هذا وصف عام وليس حكماً قانونياً بشأن استخدام أي حزمة بعينها"** — و§12.3 القوائم الخمسة والحرفية: **"لا يجوز رفض مكتبة تلقائياً بناءً على اسم الترخيص دون تحليل شروطه وسياق الاستخدام والتوزيع"** — والجسد: Stack القائم تراخيصه شائعة الاستخدام (MIT/Apache/BSD نمطاً) — وبلا فحص تراخيص آلي (§26) — وLicense Incompatibility (High).

## بيان المشكلة (Problem)

أي سياسة تراخيص تُعتمد بلا رفض اسمي أعمى؟

## محددات القرار (Decision Drivers)

الحرفيتان (لا حكم قانوني بالاسم · لا رفض تلقائي) · القوائم الخمسة · High الحرفي · §26.

## البدائل (Options)

1. **حظر GPL/AGPL اسمياً** — مرفوض: الحرفية صريحة — التحليل قبل الاسم.
2. **بلا سجل تراخيص** — مرفوض: §12.2 (7) صريح — السجل (DEP-016) يحمل License.
3. **بلا قوائم سياسة** — مرفوض: §12.3 صريح — Approved/Restricted/Prohibited/Legal Review/Unknown إلزامية.

## القرار المقترح (Proposed Decision)

سياسة **التحليل-قبل-الاسم**: القوائم الخمسة تُعتمد بقرار (بمراجعة License Reviewer) — وكل حزمة تحمل License بالسجل — وأي ترخيص Restricted يمر Legal Review بسياق الاستخدام والتوزيع — والفحص الآلي (إن اعتُمد) ضمن أداة الفحص (ADR-11219) — والحرفية قيد دائم على الأتمتة — التفصيل: [DEP-010](../engineering/development-environment/dependencies/license-compliance-policy.md).

## العواقب (Consequences)

إيجابية: امتثال موثق بلا استبعاد ظالم. سلبية: بلا أتمتة فوراً — بقرارها.

## المخاطر (Risks)

License Incompatibility (High — §25) — License Review تعالج حرفياً.

## الأثر الأمني (Security Impact)

التراخيص جزء من تقييم القبول (بند License بالعشرية).

## الأثر التشغيلي (Operational Impact)

حقل License بالسجل — بلا عبارة تشغيلية جديدة.

## الأثر على الاختبار (Testing Impact)

بلا أثر مباشر — الامتثال توثيقي.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §27). — التفصيل: [DEP-010](../engineering/development-environment/dependencies/license-compliance-policy.md).
