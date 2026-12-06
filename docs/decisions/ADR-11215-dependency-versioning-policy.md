# ADR-11215: سياسة إصدارات الاعتماديات (Dependency Versioning Policy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11215 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) — **حالة §22 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.10 — ضمن 11.1 |

## السياق (Context)

§7 Semver والحرفية: **"لكن يجب عدم افتراض أن كل الحزم تلتزم بـ Semantic Versioning بصورة مثالية"** — و§7.2 الحوكمة الفئوية الست و§7.3 التثبيت والحرفية: **"لا تُحدد أرقام إصدارات نهائية قبل تنفيذ Compatibility Audit"** — والجسد: النطاقات المجمدة (Django>=5.1,<5.3 · DRF>=3.15,<3.17 · psycopg>=3.2,<4 · pnpm 9.15.9 · Node >=20.11.0 · Python 3.12) — و§26: تعديل pyproject/package.json محظور.

## بيان المشكلة (Problem)

أي سياسة إصدارات تُعتمد دون افتراض انضباط الحزم؟

## محددات القرار (Decision Drivers)

الحرفيتان (لا افتراض Semver · لا أرقام نهائية قبل Audit) · الفئات الست · النطاقات القائمة المعتمدة-سلفاً · §26.

## البدائل (Options)

1. **Exact Pinning شامل** — مرفوض: يجمّد الإصلاحات الأمنية — والقفل يحسم فعلاً دون تصلب النطاقات.
2. **نطاقات واسعة (^آخر دائماً)** — مرفوض: Version Drift (High) — يخالف Controlled Updates.
3. **بلا سياسة فئوية** — مرفوض: §7.2 صريح — تحديث JDBC كتحديث أداة فوضى.

## القرار المقترح (Proposed Decision)

سياسة **النطاق-المقفول**: نطاقات semver ضيقة بالمفاصل (المجمدة نمطاً معتمداً) + حسم كامل بالقفل (الواقع لا الافتراض — الحرفية الأولى) + حوكمة فئوية ستية (Critical Frameworks Controlled · Security Priority · Tools Scheduled · UI Compatibility · Drivers Integration Testing · SDKs API Review) — وأي رفع يمر Compatibility Audit بقرار — التفصيل: [DEP-005](../engineering/development-environment/dependencies/dependency-versioning-policy.md).

## العواقب (Consequences)

إيجابية: ثبات مع قابلية إصلاح — الفئات تحدد الجهد. سلبية: بلا ترقيات تلقائية — بقراراتها (ADR-11222).

## المخاطر (Risks)

Version Drift (High — §25) — Lockfiles تعالج حرفياً.

## الأثر الأمني (Security Impact)

النطاق الضيق + القفل يحدان إدخال إصدارات مخترقة.

## الأثر التشغيلي (Operational Impact)

البيئات متطابقة بالحسم — بلا مفاجآت.

## الأثر على الاختبار (Testing Impact)

الترقيات تختبر مستقلة (§14.3 قاعدة 4) — الحي 22 passed نمطاً.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §27). — التفصيل: [DEP-005](../engineering/development-environment/dependencies/dependency-versioning-policy.md).
