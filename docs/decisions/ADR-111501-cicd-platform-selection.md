# ADR-111501: اختيار منصة CI/CD (CI/CD Platform Selection)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111501 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) — **حالة §24 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.15 — ضمن 11.1 |

## السياق (Context)

§21 المرشحون (GitHub Actions · GitLab CI) والحالة الحرفية: **"Selection Status: PENDING TECHNICAL EVALUATION"** — والحرفية الحاكمة: **"يجب إجراء تقييم للأدوات وفق البنية المستهدفة، لا اختيار الأدوات لمجرد انتشارها"** — والجسد: GitHub Actions فعلياً بالبنية (ci.yml الوحيد) وسلفي ADR-111407 (لا اعتماد حتى المراجعة — لا flip).

## بيان المشكلة (Problem)

أي منصة CI/CD تُعتمد لمسار التسليم؟

## محددات القرار (Decision Drivers)

الحرفية (البنية المستهدفة لا الشهرة) · الحالة الحرفية (PENDING) · الجسد (Actions فعلياً) · سلفي ADR-111407 · §28.

## البدائل (Options)

1. **GitLab CI** — مرفوض: بلا تواجد فعلي بالبنية — هجرة بلا مبرر.
2. **اعتماد Actions فوراً** — مرفوض: الحالة الحرفية (PENDING) وسلفي ADR-111407 صريحان — الاعتماد بعد التقييم.
3. **بلا منصة** — مرفوض: المسار قائم فعلاً — والتراجع بلا مبرر.

## القرار المقترح (Proposed Decision)

تأكيد **GitHub Actions** منصة CI/CD بعد التقييم التقني الكامل وقرار المشروع (الحالة الحرفية — الحرفية فوقها) — والبنية القائمة (ci.yml الوحيد) مجمدة حتى القرار (§28) — التفصيل: [D-111501](../engineering/development-environment/cicd/cicd-architecture.md).

## العواقب (Consequences)

إيجابية: الاعتماد مبنياً على التقييم لا الانتشار. سلبية: بلا اعتماد نهائي — القرار معلق بالبوابة.

## المخاطر (Risks)

Over-Engineered CI/CD (§27) — Progressive Adoption تعالج.

## الأثر الأمني (Security Impact)

Access Control وSecrets Management معايير التقييم — وسلف الأمان العشري.

## الأثر التشغيلي (Operational Impact)

ci.yml كما هو — أي توسع بقرار معتمد.

## الأثر على الاختبار (Testing Impact)

Stage 1 (CI Foundation — §30) منفذ فعلاً نمطاً.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §29). — التفصيل: [D-111501](../engineering/development-environment/cicd/cicd-architecture.md).
