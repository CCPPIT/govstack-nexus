# ADR-11183: استراتيجية أمن الصور (Image Security Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11183 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) — **حالة §19 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.7 — ضمن 11.1 |

## السياق (Context)

§12.1 الضوابط SEC-CON-001..004/006/009..012 (Non-Root · Minimal Base · Pinned · Scanning · Least Privilege · Dependency Auditing · Provenance · Runtime Restrictions · Supply Chain) و§12.2 الثمانية (لا privileged بلا مبرر · لا Docker Socket · Read-Only FS · Capabilities · Limits · **تجنب latest بالحرجة** · مراجعة Dockerfile قبل الدمج · الحرفية: **"عدم اعتبار Container Isolation بديلاً عن Security Architecture"**) — والجسد: tags مثبتة بلا latest (منفذ جزئياً) · فجوتا Non-Root/Port — وImage Vulnerabilities High (§22) — و§23: لا بناء ولا تنزيل Base Images.

## بيان المشكلة (Problem)

أي استراتيجية أمن صور تُعتمد قبل أول بناء معتمد؟

## محددات القرار (Decision Drivers)

الضوابط الاثنا عشر · الاعتبارات الثمانية · الحرفية الحاكمة · Image Vulnerabilities High · الجسد (slim/alpine · tags مثبتة) · §23.

## البدائل (Options)

1. **بناء وفحص الصور الآن (scan)** — مرفوض: §23 (تنزيل Base Images وبناء محظوران).
2. **الاعتماد على عزل الحاويات وحده** — مرفوض: الحرفية صريحة ("ليس بديلاً").
3. **latest tags للمرونة** — مرفوض: "تجنب استخدام latest في الصور الحرجة" حرفياً.

## القرار المقترح (Proposed Decision)

استراتيجية **الضوابط-معيار-الاعتماد**: الاثنا عشر معيار قبول لأي Image (بقرار ADR-11175/11176 للتنفيذ) — الأمن قبل البناء: Dockerfiles بمراجعة (§12.2) · الصور pinned · non-root · minimal — والأمن بعد البناء: Image Scanning بقرار CI (ADR-11185) · Provenance · Runtime Restrictions تقييمها — والفجوتان الموثقتان تسجلان بحالتهما — التفصيل: [CON-009](../engineering/development-environment/containers/security-checklist.md).

## العواقب (Consequences)

إيجابية: لا صورة غير ممنهجة تُبنى — الحرفية حاكمة. سلبية: بلا فحص فعلي الآن — بلا بناء أصلاً.

## المخاطر (Risks)

Image Vulnerabilities (High — §22) — Scanning والضوابط تعالجان.

## الأثر الأمني (Security Impact)

هذا القرار هو الاستراتيجية — Supply Chain (SEC-CON-012) الشامل.

## الأثر التشغيلي (Operational Impact)

معيار مراجعة موحد — لا تفاوت بين الصورتين والمستقبلية.

## الأثر على الاختبار (Testing Impact)

صفر أثر مباشر — الفحص CI مستقبلاً.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §24). — التفصيل: [CON-009](../engineering/development-environment/containers/security-checklist.md).
