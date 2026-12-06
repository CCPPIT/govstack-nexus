# ADR-11132: تبنّي Docker Desktop (Docker Desktop Adoption)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11132 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.2 — ضمن 11.1 |

## السياق (Context)

§13 حرفياً: **"Docker Desktop خيار مرشح"** و**"لا يتم تشغيل Docker أو تثبيته قبل الموافقة"** — التقييم السبعة (بها WSL2 Requirements وLicense and Usage Terms) — وDocker بحالة Should Have — Pending Evaluation (MoSCoW) والبنية compose قائمة التعريف.

## بيان المشكلة (Problem)

متى وكيف يُعتمد Docker Desktop وما شروط البوابة، دون تشغيل الآن؟

## محددات القرار (Decision Drivers)

التقييم السبعة حرفياً · ترابط القرار مع WSL2 (PENDING EVALUATION — ADR-11123) · Device Audit NOT PERFORMED · §23 · ترخيص الاستخدام.

## البدائل (Alternatives)

1. **التثبيت الآن** — مرفوض: §23 و§13 حرفياً.
2. **الاستبعاد الكلي** — مرفوض: البنية compose قائمة والخيار مرشح بفوائد موثقة.
3. **Docker بلا WSL2 assessment** — مرفوض: التقييم السبعة يتضمن WSL2 Requirements — القراران مرتبطان.

## القرار المقترح (Proposed Decision)

الاعتماد **معلق ببوابة شروط**: Device Audit + استيفاء التقييم السبعة + قرار WSL2 المرتبط + مراجعة License and Usage Terms + موافقة مستقلة — والبدائل الحية (المسار الأصلي) قائمة — "لا يتم فرض Docker على المطور" (عرف ADR-11109) — التفصيل: [WSA-011](../engineering/development-environment/workstation/container-tooling-assessment.md).

## العواقب (Consequences)

إيجابية: بوابة قرار شفافة تشمل الترخيص. سلبية: الخدمات المحلية بالحاوية متاحة عند الاعتماد حصراً.

## المخاطر (Risks)

استهلاك موارد غير مقاس — Device Audit والقياس يعالجان (WSA-015).

## الأثر الأمني (Security Impact)

Image Review (§15) — صور رسمية + .dockerignore + مراجعة دورية.

## الأثر التشغيلي (Operational Impact)

docker:up/down موحدان جاهزان — التشغيل بعد الموافقة حصراً.

## الأثر على الاختبار (Testing Impact)

الاختبارات بلا Docker نهائياً (:memory:) — استقلالية كاملة.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §24). — التفصيل: [WSA-011](../engineering/development-environment/workstation/container-tooling-assessment.md).
