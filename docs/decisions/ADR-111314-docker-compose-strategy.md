# ADR-111314: استراتيجية Docker Compose (Docker Compose Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111314 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) — **حالة §23 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.13 — ضمن 11.1 |

## السياق (Context)

§17: **"يمكن تقييم Docker Compose لتشغيل خدمات التكامل المحلية"** — ومجموعات الخدمات الخمس (§17.1) والقواعد التسعة (§17.2) والحرفية الحاكمة: **"لا يتم إنشاء Docker Compose Files في هذه المرحلة"** — والجسد: **ملف compose واحد فقط** بالجرد (infrastructure/docker/docker-compose.yml — سلف الحاويات — بلا خدمات محاكاة — فحص آلي) — و§27 (الإنشاء محظور).

## بيان المشكلة (Problem)

أي استراتيجية compose تُعتمد دون تضخيم البنية؟

## محددات القرار (Decision Drivers)

الحرفية (لا إنشاء هذه المرحلة) · القواعد التسعة (الأمان والحصانة والCleanup) · الجسد (الملف الواحد المجمد) · سلف الحاويات (CON) · §27.

## البدائل (Options)

1. **Compose جديد الآن** — مرفوض: الحرفية صريحة ("لا يتم إنشاء Docker Compose Files في هذه المرحلة") + §27.
2. **تعديل الملف القائم** — مرفوض: الجسد المجمد — سلف الحاويات معتمد-باللصق (بلا تعديل).
3. **بلا تقييم للأبد** — مرفوض: Mock Services وSupporting Services مستقبلية تحتاج تشغيلاً منسقاً.

## القرار المقترح (Proposed Decision)

استراتيجية **التقييم-دون-الإنشاء**: مجموعات الخدمات الخمس والقواعد التسعة معيار أي compose مستقبلي (Images مثبتة الإصدارات بعد التقييم · فصل Networks · لا Secrets بالImages · Volumes بسياسة · Health Checks · Resource Limits · منع التعريض للإنترنت دون مبرر · Cleanup Strategy · فصل بيانات الاختبار) — والإنشاء بقرار معتمد بعد البوابة (§28: Local Integration Environment Setup بعد Implementation Authorization) — والملف القائم مجمد بلا تعديل — التفصيل: [D-111314](../engineering/development-environment/testing/integration/local-integration-environment.md).

## العواقب (Consequences)

إيجابية: لا تضخيم — المعيار جاهز للتنفيذ المأذون. سلبية: بلا بيئة compose محاكاة — الفجوة بقرارها.

## المخاطر (Risks)

Environment Drift (§26) — "Reproducible Configuration" والإصدارات المثبتة تعالج.

## الأثر الأمني (Security Impact)

لا Secrets بالImages ومنع التعريض — قيدان دائمان من القواعد التسعة.

## الأثر التشغيلي (Operational Impact)

compose الوحيد المجمد — أي توسع بقرار منفصل معتمد.

## الأثر على الاختبار (Testing Impact)

Data Services (PostgreSQL) بقرار D-111205 — لا قاعدة اختبار الآن (§27).

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §29). — التفصيل: [D-111314](../engineering/development-environment/testing/integration/local-integration-environment.md).
