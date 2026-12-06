# ADR-11185: استراتيجية بناء الحاويات بــCI (CI Container Build Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11185 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) — **حالة §19 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.7 — ضمن 11.1 |

## السياق (Context)

§16 الخط المرجعي (Code Quality → Unit → Integration → **Docker Build** → **Image Scan** → Build Validation) والحرفية: **"لا يجب نشر Image إلى Registry أو بيئة إنتاج دون موافقة وسياسة Release واضحة"** — والجسد المجمد: ci.yml (Quality + Unit + Layers — **صفر docker mentions — فحص آلي**) — و§23: تعديل ملفات المشروع محظور.

## بيان المشكلة (Problem)

متى وكيف تُدمج مراحل البناء والفحص بــCI؟

## محددات القرار (Decision Drivers)

الحرفية (لا نشر) · الجسد المجمد · Image Vulnerabilities High (Scan قبل الاستخدام) · الفصل الحاسم (:memory: — أي Integration حاوياتي بقرار) · §23.

## البدائل (Options)

1. **إضافة Docker Build/Scan إلى ci.yml الآن** — مرفوض: §23 (تعديل ملفات المشروع) + بلا صور معتمدة البناء.
2. **نشر Registry في CI** — مرفوض: الحرفية صريحة — Future Assessment (CON-002).
3. **Integration tests بحاويات في CI** — مرفوض مؤقتاً: يعدّل عزل testing.py المعتمد — بقرار مستقل.

## القرار المقترح (Proposed Decision)

استراتيجية **التأخير-المعتمد**: مرحلتا Docker Build وImage Scan تُضافان بقرار CI معتمد **بعد** اعتماد استراتيجية البناء (CON-013) وقراري الصور (11175/11176) — والترتيب: Quality → Unit → (Integration بقرار) → Build → Scan → Validation — والنشر بلا — ci.yml يتجمد الآن — التفصيل: [CON-014](../engineering/development-environment/containers/ci-integration-proposal.md).

## العواقب (Consequences)

إيجابية: لا تكاليف CI بلا صور — الترتيب محكم. سلبية: بلا تحقق بناء آلي الآن — موثق بالحرفية.

## المخاطر (Risks)

Image Vulnerabilities (High — §22) — Scan بمرحلة CI قبل الاستخدام يعالج.

## الأثر الأمني (Security Impact)

الفحص الآلي شرط الاستخدام — Supply Chain مكتمل بالتدفق.

## الأثر التشغيلي (Operational Impact)

زمن CI الحالي محفوظ (بلا بناء) — الامتداد بقرار.

## الأثر على الاختبار (Testing Impact)

الخط الحي (Quality+Unit+Layers) بلا تغيير — 22 passed حي.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §24). — التفصيل: [CON-014](../engineering/development-environment/containers/ci-integration-proposal.md).
