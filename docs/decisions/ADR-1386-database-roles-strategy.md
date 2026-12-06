# ADR-1386: استراتيجية أدوار قاعدة البيانات (Database Roles Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1386 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) — **حالة §21 الحرفية: Proposed** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.5 — ضمن 11.1 |

## السياق (Context)

§9: مبدأ الحد الأدنى + الأدوار الخمسة + قواعد الأمن الست — **"يجب تحديد التصميم النهائي للصلاحيات وفق بيئة التشغيل وسياسة الأمن"** حرفياً — والقائم: **nexus_dev** دور تطبيق عادي وحيد (لا superuser بالتكوين — قاعدتا §9.3 1-2 ملتزمتان بالغياب) — لا Admin ولا Migrator ولا Readonly منشأة (§25 حصراً).

## بيان المشكلة (Problem)

أي تصميم أدوار يُعتمد رسمياً وكيف يتوسع عند أول بيئة مشتركة؟

## محددات القرار (Decision Drivers)

الأدوار الخمسة حرفياً · القواعد الست · §25 (لا إنشاء Database Users/Roles) · Uncontrolled Database Access (**Critical**) · حرفية §11.1.4 (Backend مصدر الحقيقة).

## البدائل (Alternatives)

1. **إنشاء الأدوار الخمسة الآن** — مرفوض: §25 حصراً (بندا إنشاء Users وRoles).
2. **superuser للتطوير للسهولة** — مرفوض: القاعدتان 1-2 صريحتان.
3. **دور واحد لكل شيء نهائياً** — مرفوض: يخالف Least Privilege عند أول بيئة مشتركة.

## القرار المقترح (Proposed Decision)

استراتيجية **الخمسة عند الحاجة**: nexus_dev يظل دور التطبيق الوحيد للتطوير المحلي — والأدوار الأربعة المتبقية (Admin · Migrator · Readonly · Testing) تُنشأ عند أول بيئة مشتركة/نشر بقرارها المعتمد وفق سياسة الأمن (حرفياً) — المبدأ الحد الأدنى قيداً ملزماً — التفصيل: [DBE-007](../engineering/development-environment/database/access-control-specification.md).

## العواقب (Consequences)

إيجابية: بلا حمل صلاحيات بلا حاجة — القائم ملتزم أصلاً. سلبية: الفصل التفصيلي معلق بقرارات بيئاتها.

## المخاطر (Risks)

Uncontrolled Database Access (**Critical**) — الحد الأدنى والقاعدتان 1-2 يعالجان.

## الأثر الأمني (Security Impact)

لا superuser للتطبيق — صلاحيات مخففة بالتصميم.

## الأثر التشغيلي (Operational Impact)

دور واحد بسيط للتطوير — تعقيد الأدوار عند الحاجة فقط.

## الأثر على الاختبار (Testing Impact)

Testing Role مستقبلي — :memory: بلا أدوار أصلاً.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §26). — التفصيل: [DBE-007](../engineering/development-environment/database/access-control-specification.md).
