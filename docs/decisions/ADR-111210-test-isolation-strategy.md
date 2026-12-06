# ADR-111210: استراتيجية عزل الاختبارات (Test Isolation Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111210 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) — **حالة §23 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.12 — ضمن 11.1 |

## السياق (Context)

§4.2 العزل السبعة المطلق (Database Instances · Credentials · Storage Buckets · Authentication Secrets · External Service Accounts · Queues · Cache Namespaces) و§7.3 الاستراتيجيات السبعة والمطلقة: **"يجب عدم تنفيذ عمليات Cleanup على أي قاعدة بيانات غير مخصصة للاختبار"** و§17.3: **"لا يجوز تشغيل اختبارات متوازية على قاعدة بيانات مشتركة دون ضمان عزل البيانات والمعاملات"** — والجسد الحي: :memory: + EAGER + DJANGO_SETTINGS_MODULE testing — عزل جذري منفذ.

## بيان المشكلة (Problem)

أي استراتيجية عزل تُعتمد فوق الجذري القائم؟

## محددات القرار (Decision Drivers)

المطلقات الثلاث · الجسد الحي (العزل منفذ فعلاً) · سلاسل العزل السلفية (DBE-005 · LDW-010) · §26 Shared Database State.

## البدائل (Options)

1. **قاعدة مشتركة dev/testing** — مرفوض: السبعة المطلق حرفياً — والفصل الحاسم سلفاً.
2. **توازي بلا عزل** — مرفوض: الحرفية صريحة ("لا يجوز... دون ضمان عزل") — Flaky مصدره.
3. **Cleanup متسع** — مرفوض: المطلقة ("عدم تنفيذ Cleanup على غير قاعدة الاختبار") — "Database Data: Never Automatically Delete" سلفاً.

## القرار المقترح (Proposed Decision)

استراتيجية **العزل-الجذري-الحصين**: بيئة Testing معزولة بنيوياً (السبعة المطلق — منفذة فعلاً: :memory: بلا credentials ووسيط وأسرار) — والاستراتيجيات السبعة (Reset بنيوي ب:memory: · Rollback بpytest-django) — والتوازي المستقبلي (Workers بعزل مستقل لكل worker) بقرار معتمد — وCleanup حصراً على قواعد الاختبار — التفصيل: [D-111208](../engineering/development-environment/testing/test-isolation-policy.md).

## العواقب (Consequences)

إيجابية: صفر تداخل — الاستقرار الحي (صفر flaky) نتيجة مباشرة. سلبية: بلا توازي الآن — بقراره.

## المخاطر (Risks)

Shared Database State (§26) — "Database Isolation" تعالج حرفياً.

## الأثر الأمني (Security Impact)

لا Credentials مشتركة — الاختبارات لا ترى الإنتاج أبداً.

## الأثر التشغيلي (Operational Impact)

DJANGO_SETTINGS_MODULE تحكم صريح — لا قيم افتراضية خطرة.

## الأثر على الاختبار (Testing Impact)

العزل الجذري سبب الاستقرار الحي — يظل معياراً.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §29). — التفصيل: [D-111208](../engineering/development-environment/testing/test-isolation-policy.md).
