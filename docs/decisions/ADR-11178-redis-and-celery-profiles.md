# ADR-11178: ملامح Redis وCelery (Redis and Celery Profiles)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11178 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) — **حالة §19 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.7 — ضمن 11.1 |

## السياق (Context)

§6.2: redis وcelery-worker "**extended**" حرفياً — و§6.3: Extended Profile (Standard + Redis · Celery Worker · MinIO) والحرفية: **"لا يعني وجود Profile أن الخدمات المرتبطة به أصبحت متطلبات أساسية"** — والسلفان الحاكمان: ADR-1418/1420 (11.1.6 — **Conditional**: لا Redis لمجرد Django · الحوكمة الثمانية بلا مهام أعمال) — والجسد: الحاويتان معلنتان بالcompose القائم — و§23.

## بيان المشكلة (Problem)

كيف تُنمذج الخدمتان الشرطيتان داخل معمارية Compose Profiles دون تحويلهما لمتطلبات؟

## محددات القرار (Decision Drivers)

"extended" الحرفية · الحرفية ("لا يعني...") · السلفان Conditional (لا flip) · تصنيف 11.1.6 §4.2 ("يجب عدم اعتبار جميع الخدمات مطلوبة") · §23 (لا تشغيل Celery ولا تعديل).

## البدائل (Options)

1. **رفع الخدمتين إلى core** — مرفوض: يقلب الحرفية والسلف — Conditional لا core.
2. **إزالة الخدمتين من compose** — مرفوض: §23 + إعلان معتمد سابقاً (لا إيقاف غير مصرح).
3. **النمذجة بلا profiles** — مرفوض: تفقّد "تشغيل الحد الأدنى دون إجبار" (§6.2).

## القرار المقترح (Proposed Decision)

نمذجة **extended-الشرطي**: الخدمتان ضمن Extended Profile (Proposed) — اعتمادهما التشغيلي مقترن بقراري السلفين (1418/1420 — عند أول حاجة موثقة) — والprofile آلية تنظيم لا اعتماد (الحرفية) — والتشغيل الانتقائي القائم (`up service`) يجسد الحد الأدنى اليوم — التفصيل: [CON-003](../engineering/development-environment/containers/compose-design.md).

## العواقب (Consequences)

إيجابية: سلاسل 11.1.6 متسقة — النمذجة بلا تحويل حالة. سلبية: بلا profiles منشأة — بقرار التنفيذ (§23).

## المخاطر (Risks)

Unnecessary Services (Medium — §22) — الحرفية والسلفان يعالجان.

## الأثر الأمني (Security Impact)

عدم نشر Redis للعامة (§7.2) — Conditional 11.1.6 متسق.

## الأثر التشغيلي (Operational Impact)

الحاويتان المعلنتان idle — بلا استثمار جديد.

## الأثر على الاختبار (Testing Impact)

EAGER يتجاوز الوسيط — عزل مثبت.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §24). — التفصيل: [CON-003](../engineering/development-environment/containers/compose-design.md).
