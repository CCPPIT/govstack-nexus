# ADR-111312: محاكاة تخزين الكائنات (Object Storage Simulation)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111312 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) — **حالة §23 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.13 — ضمن 11.1 |

## السياق (Context)

§15.1 الحرفية: **"يجب توفير بيئة اختبار للتعامل مع الملفات دون استخدام Storage Production"** — والخيارات الأربعة (Temporary Local · MinIO · Filesystem Fake · Dedicated Cloud Sandbox) والسيناريوهات العشرة (§15.3) والحرفية الحاكمة: **"يجب أن تتضمن الاختبارات فحص أسماء الملفات ومحتواها ونوعها وحدود حجمها، إضافة إلى ضوابط الوصول"** — والجسد: infrastructure/ بلا object-storage (جرد فعلي — §27: تثبيت MinIO محظور).

## بيان المشكلة (Problem)

أي بيئة تخزين اختبار تُعتمد؟

## محددات القرار (Decision Drivers)

الحرفيتان (لا Storage Production · الفحص الرباعي والضوابط) · الخيارات الأربعة · الجرد (بلا بنية تخزين) · §27.

## البدائل (Options)

1. **Storage Production بالاختبارات** — مرفوض: الحرفية صريحة ("دون استخدام Storage Production").
2. **MinIO فورياً** — مرفوض: §27 (التثبيت محظور) — والقرار بعد مراجعة الحاجة.
3. **بلا فحص محتوى** — مرفوض: الحرفية الحاكمة ("فحص أسماء الملفات ومحتواها ونوعها وحدود حجمها... وضوابط الوصول").

## القرار المقترح (Proposed Decision)

بيئة **التخزين-التجريبية-المضبوطة**: الخيار بقرار معتمد (Temporary Local نمطاً للبساطة ثم MinIO عند حاجة S3-Compatible فعلية) — والعشرة إطار قبول (Upload/Download/Not Found/Invalid Type/Max Size/Unauthorized/Unavailable/Duplicate Key/Metadata/Integrity) — والفحص الرباعي وضوابط الوصول قيود دائمة — والبناء بقرار — التفصيل: [D-111313](../engineering/development-environment/testing/integration/object-storage-simulation-specification.md).

## العواقب (Consequences)

إيجابية: ملفات المنصة تختبر بلا إنتاج. سلبية: بلا بيئة تخزين — الفجوة بقرارها.

## المخاطر (Risks)

Unauthorized Access بالتخزين — ضوابط الوصول والحرفية تعالجان.

## الأثر الأمني (Security Impact)

جوهر القرار — الفحص الرباعي والوصول.

## الأثر التشغيلي (Operational Impact)

TEST_OBJECT_STORAGE_ENDPOINT بالإعدادات المستقبلية (D-111315).

## الأثر على الاختبار (Testing Impact)

INT-002/009 مدخلان — العشرة إطار القبول.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §29). — التفصيل: [D-111313](../engineering/development-environment/testing/integration/object-storage-simulation-specification.md).
