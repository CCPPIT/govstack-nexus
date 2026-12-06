# ADR-111503: معمارية البناء (Build Architecture)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111503 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) — **حالة §24 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.15 — ضمن 11.1 |

## السياق (Context)

§6.1 المكونات المستهدفة (Frontend · Backend · Shared Components) و§6.2 التحقق الثماني — **والجسد الحي**: البناء منفذ فعلاً (turbo build + Build Validation بالCI "pnpm --filter @nexus/web build") والصور معرفة (Dockerfiles ×2 — سلف CON المجمدة).

## بيان المشكلة (Problem)

أي معمارية بناء تُعتمد فوق الحي؟

## محددات القرار (Decision Drivers)

التحقق الثماني · الجسد (بناء فعلي + Dockerfiles) · سلف التوحيد (turbo — One Project) · §28.

## البدائل (Options)

1. **بناءات منفصلة غير موحدة** — مرفوض: turbo الحي موحد فعلاً — التشتت يعارض.
2. **Dockerfiles جديدة الآن** — مرفوض: §28 (إنشاء Dockerfiles محظور) — والملفان القائمان مجمدان.
3. **بلا معمارية بناء** — مرفوض: CD-002 هدف معلن — والبناء يعمل فعلاً.

## القرار المقترح (Proposed Decision)

معمارية **البناء-الموحد-المجسد**: turbo build موحد (الحي فعلاً) للمكونات الثلاثية — والتحقق الثماني إطار قبول كل Build — وDockerfiles ×2 المجمدة أساس الصور المستقبلية (بلا تعديل — الامتداد بقرار) — والمخرجات موحدة قابلة للتتبع (Metadata — §6.2) — التفصيل: [D-111502](../engineering/development-environment/cicd/build-strategy.md).

## العواقب (Consequences)

إيجابية: لا هجرة — البناء الحي معتمد نمطاً. سلبية: بلا Artifacts منشأة — بقرارها.

## المخاطر (Risks)

Over-Engineered CI/CD (§27) — دور محدد.

## الأثر الأمني (Security Impact)

"No Unapproved Secrets in Build Artifacts" (§6.2) — قيد دائم.

## الأثر التشغيلي (Operational Impact)

turbo build القائم كما هو — بلا انقطاع.

## الأثر على الاختبار (Testing Impact)

Stage 01..07 (سلف D-111408) تغذي البناء — Build Validation حي.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §29). — التفصيل: [D-111502](../engineering/development-environment/cicd/build-strategy.md).
