# ADR-11173: استراتيجية WSL2 (WSL2 Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11173 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) — **حالة §19 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.7 — ضمن 11.1 |

## السياق (Context)

§14.2 الحرفيتان: **"لا يُفترض أن WSL2 مفعّل أو أن Docker Desktop مثبت"** و**"ولا يجوز تفعيل WSL2 أو تغيير إعدادات النظام دون موافقة صريحة"** — والمقارنات المطلوبة: Windows Filesystem مقابل WSL2 Filesystem · أداء Bind Mounts · استهلاك الذاكرة · توافق الأدوات — والسلف: DBE-003 (PENDING DECISION — Native/WSL2/Docker) وWSA-011.2 — و§23: تفعيل WSL2 وتعديل Windows محظوران.

## بيان المشكلة (Problem)

متى وكيف يُحسم مسار WSL2 مقابل Windows Filesystem؟

## محددات القرار (Decision Drivers)

الحرفيتان (لا افتراض · لا تفعيل دون موافقة) · المقارنات الأربع بالقياس · السلفان · §23 · File Watching Reliability (§8.3).

## البدائل (Options)

1. **تفعيل WSL2 الآن لتحسين الأداء** — مرفوض: الحرفية صريحة + §23 — بلا قياس ولا موافقة.
2. **استبعاد WSL2 نهائياً** — مرفوض: قد يكون الأمثل أداءً — الاستبعاد بقياس لا بتحيز.
3. **بلا توثيق للمسارين** — مرفوض: المقارنة مطلوبة حرفياً — القرار الجاهز.

## القرار المقترح (Proposed Decision)

استراتيجية **القياس-قبل-الحسم**: توثيق المسارين (Windows FS · WSL2 FS) بمقاييسهما المطلوبة — والتفضيل المبدئي (WSL2 FS أداءً للbind mounts وfile watching) **فرضية تختبر بالقياس** لا حقيقة معتمدة — والحسم بقرار معتمد مع موافقة صريحة على أي تفعيل نظام — التفصيل: [CON-012](../engineering/development-environment/containers/windows-wsl2-compatibility.md).

## العواقب (Consequences)

إيجابية: قيد مطلق يحفظ استقرار محطة المطوّر. سلبية: بلا قياس فعلي الآن — الموثق بالحرفية.

## المخاطر (Risks)

Windows File Performance (Medium/High — §22) — WSL2 Evaluation تعالجه بالقياس.

## الأثر الأمني (Security Impact)

لا تغييرات نظام صامتة — كل تفعيل موثق ومعتمد.

## الأثر التشغيلي (Operational Impact)

سير العمل القائم (PowerShell + محلي) بلا انقطاع.

## الأثر على الاختبار (Testing Impact)

صفر أثر — الاختبار مستقل عن الملفات والنظام.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §24). — التفصيل: [CON-012](../engineering/development-environment/containers/windows-wsl2-compatibility.md).
