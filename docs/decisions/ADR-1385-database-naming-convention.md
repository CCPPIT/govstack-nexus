# ADR-1385: سياسة تسمية قواعد البيانات (Database Naming Convention)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1385 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) — **حالة §21 الحرفية: Proposed** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.5 — ضمن 11.1 |

## السياق (Context)

§8 الأمثلة الست (govstack_nexus_dev/test/staging · govstack_app · govstack_migrator · govstack_readonly) — **"هذه أسماء مقترحة وليست موارد تم إنشاؤها"** حرفياً + القواعد الست — **والقائم فعلاً**: govstack_nexus (قاعدة التطوير) وnexus_dev (دور التطبيق) + nexus_pgdata/nexus_redisdata (الأحجام) — لاحقة المستودع nexus_ مقابل لاحقة الأمثلة govstack_.

## بيان المشكلة (Problem)

أي سياسة تسمية تُعتمد رسمياً — لاحقة المستودع القائمة (nexus_) أم أمثلة المواصفة (govstack_)؟

## محددات القرار (Decision Drivers)

القواعد الست حرفياً (واضحة · lowercase · snake_case · بلا أسماء عامة · فصل التطبيق عن البشر · لا مشاركة الصلاحيات) · القائم الحي الملتزم بها · §25 (لا إنشاء موارد) · اتساق الأحجام الحاوية القائمة (nexus_*).

## البدائل (Alternatives)

1. **تبني أمثلة §8 حرفياً (govstack_*)** — مرفوض جزئياً: يفكك اتساق nexus_ القائم (أسماء الحاويات والأحجام والقاعدة) دون فائدة.
2. **أسماء عشوائية لكل بيئة** — مرفوض: يكسر القواعد الست.
3. **إعادة تسمية القائم** — مرفوض: §25 + الحجم الدائم يحفظ الاسم.

## القرار المقترح (Proposed Decision)

اعتماد سياسة التسمية **بالقواعد الست** مع البادئة القائمة **nexus_** للموارد المحلية (nexus_dev قاعدة/دور · لاحقات _test/_staging مستقبلية) — وأسماء الأدوار التفصيلية (nexus_app · nexus_migrator · nexus_readonly) عند إنشائها بقرار — والأمثلة §8 مرجع النمط لا الأسماء الحرفية — التفصيل: [DBE-006](../engineering/development-environment/database/naming-convention.md).

## العواقب (Consequences)

إيجابية: قرار مؤسس بالقواعد والاتساق القائم — بلا إعادة تسمية. سلبية: الانحراف الاسمي عن أمثلة المواصفة موثق بقرار (التقاطع المستقبلي مع govstack_* يتقاس عند النشر).

## المخاطر (Risks)

Local Environment Drift (Medium) — السياسة الموحدة تعالج.

## الأثر الأمني (Security Impact)

فصل الهويات (قاعدة 5) أساس الأدوار الأمنية.

## الأثر التشغيلي (Operational Impact)

أسماء متوقعة قابلة للإسناد بالسجلات والأوامر.

## الأثر على الاختبار (Testing Impact)

:memory: بلا اسم مورد — صفر أثر.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §26). — التفصيل: [DBE-006](../engineering/development-environment/database/naming-convention.md).
