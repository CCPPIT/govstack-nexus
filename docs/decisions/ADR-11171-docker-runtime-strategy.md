# ADR-11171: استراتيجية بيئة تشغيل Docker (Docker Runtime Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11171 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) — **حالة §19 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.7 — ضمن 11.1 |

## السياق (Context)

§3.1: Docker Engine "Container Runtime — **Proposed**" حرفياً — والجسد المعلن المجمد: compose الخمس الحاويات (REP-009) + Dockerfiles المعلنان + .dockerignore (ROOT-006) — والحرفية الحاكمة: **"هذه الوثيقة تحدد التصميم المستهدف فقط. لا تعني الموافقة على تثبيت Docker أو إنشاء Dockerfiles أو تشغيل Containers"** — و§23: Docker Installation NOT AUTHORIZED.

## بيان المشكلة (Problem)

أي استراتيجية runtime تُعتمد تصميمياً وكيف تُحكم التثبيتات القادمة؟

## محددات القرار (Decision Drivers)

الحالة الحرفية Proposed · الجسد المعلن القائم (لا يُهدم) · §23 (بلا تثبيت) · التوافق العشري §1 · أهداف §2 العشرة.

## البدائل (Options)

1. **تثبيت Docker الآن وبدء التنفيذ** — مرفوض: §23 حصراً + NOT AUTHORIZED.
2. **بلا حاويات إطلاقاً (تشغيل محلي خالص)** — مرفوض جزئياً: يهدم الجسد المعلن المعتمد من مراحل سابقة (REP-009).
3. **اعتماد runtime بديل فوراً** — مرفوض: التقييم بلا قياس فعلي (لا بيئة تشغيل).

## القرار المقترح (Proposed Decision)

Docker Engine **المرشح المعتمد بتصميم** (Proposed حرفياً): كل بناء وتشغيل لاحق يمر ببوابة تنفيذ معتمدة — والجسد المعلن يتجمد بلا أي تعديل حتىئذ — والتثبيت (إن وافق) بقرار ADR-11172 (اختيار الحزمة) وADR-11173 (WSL2) — التفصيل: [CON-002](../engineering/development-environment/containers/docker-runtime-evaluation.md).

## العواقب (Consequences)

إيجابية: إطار حكم واضح يمنع تثبيتات عشوائية — الجسد محفوظ. سلبية: بلا بيئة تشغيل فعلي الآن — موثق بالحرفية.

## المخاطر (Risks)

Runtime Incompatibility (High — §22) — التوافق العشري يقيّم قبل التثبيت.

## الأثر الأمني (Security Impact)

لا أسطح تشغيل جديدة قبل المراجعة — أمن الصور بADR-11183.

## الأثر التشغيلي (Operational Impact)

الأوامر التوثيقية §18 مرجع لاحق — لا تنفيذ حالياً.

## الأثر على الاختبار (Testing Impact)

الفصل الحاسم يبقى: الاختبار :memory: + EAGER بلا حاويات.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §24). — التفصيل: [CON-002](../engineering/development-environment/containers/docker-runtime-evaluation.md).
