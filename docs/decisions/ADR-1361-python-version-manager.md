# ADR-1361: مدير إصدارات Python (Python Version Manager)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1361 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) — **حالة §21 الحرفية: Pending** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.4 — ضمن 11.1 |

## السياق (Context)

§5.3 خيارات التقييم الأربعة (Python Official Installer · py Launcher · uv · pyenv-win) — **"Decision: PENDING TECHNICAL REVIEW"** و**"يجب اختيار أداة واحدة مناسبة بدلاً من إدخال عدة أدوات لإدارة المهمة نفسها دون حاجة"** حرفياً — والقائم: setup-dev.ps1 يفحص python فقط (بلا مدير) — المنصة Windows (WSA).

## بيان المشكلة (Problem)

أي أداة واحدة تدير إصدارات Python على Windows دون تكرار؟

## محددات القرار (Decision Drivers)

الأربعة حرفياً · "أداة واحدة" · Device Audit المعلن (WSA-011.2) · §25 (لا تثبيت) · تقاطع uv مع قرار الاعتماديات (ADR-1363).

## البدائل (Alternatives)

1. **pyenv-win إلزامياً الآن** — مرفوض: §25 + المراجعة المعلقة.
2. **uv لكل شيء (إصدار + اعتماديات)** — مرفوض مؤقتاً: قراران منفصلان (هذا + ADR-1363) — التدقيق الموحد يحسم التقاطع.
3. **أكثر من أداة معاً** — مرفوض: الحرفية صريحة "أداة واحدة".

## القرار المقترح (Proposed Decision)

التقييم الموثق بالأربعة حرفياً بمصفوفة BE-019 — الحسم بعد "PENDING TECHNICAL REVIEW" والمراجعة — الأرجح: py Launcher/Official للأساس البسيط أو uv إن فاز بالمعايير السبعة مع ADR-1363 — والفحص القائم بsetup-dev.ps1 يظل ضابط التوافق — التفصيل: [BE-002](../engineering/development-environment/backend/python-runtime-specification.md).

## العواقب (Consequences)

إيجابية: خيارات موثقة بمعايير موحدة. سلبية: بلا مدير فعلي الآن — requires-python + الفحص الحلان الحاليان.

## المخاطر (Risks)

Python Version Conflict (High) — قرار ADR-1360 المكمل يعالج.

## الأثر الأمني (Security Impact)

مصادر رسمية موثوقة حصراً (حوكمة المصادر).

## الأثر التشغيلي (Operational Impact)

انتقال موحد بين الإصدارات عند الحسم.

## الأثر على الاختبار (Testing Impact)

بيئة الاختبار المعزولة تكفي الآن — لا تغيير.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §26). — التفصيل: [BE-002](../engineering/development-environment/backend/python-runtime-specification.md).
