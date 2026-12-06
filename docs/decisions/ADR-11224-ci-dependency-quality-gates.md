# ADR-11224: بوابات جودة الاعتماديات بالCI (CI Dependency Quality Gates)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11224 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) — **حالة §22 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.10 — ضمن 11.1 |

## السياق (Context)

§18.1 المسار العشري و§18.2 المتطلبات الثمانية و§18.3 البوابات الأربع (PASS · PASS WITH WARNINGS · BLOCKED · FAILED) والحرفية: **"يجب أن تكون قواعد الحظر واضحة ومتناسبة مع مستوى الخطر"** — والجسد: ci.yml ينفذ (pnpm/action-setup@v4 من packageManager · setup-node cache pnpm · **"pnpm install --frozen-lockfile" حرفياً** · format:check · lint · test) — وفجواته: صفر Security Scan وLicense Review وSBOM (§26: التشغيل محظور) — وCON-014 سلفياً (لا CI/CD Pipelines جديدة).

## بيان المشكلة (Problem)

أي بوابات جودة تُعتمد وكيف تتدرج مع الخطر؟

## محددات القرار (Decision Drivers)

البوابات الأربع · الحرفية (التناسب) · الجسد المنفذ (frozen + tests) · ADR-11219 (الأداة) · §26.

## البدائل (Options)

1. **إضافة خط فحص أمني لci.yml الآن** — مرفوض: §26 (تشغيل Security Scans محظور) + CON-014 (لا خطوط جديدة).
2. **حظر شامل لأي ثغرة (BLOCKED للجميع)** — مرفوض: الحرفية ("متناسبة") — Low بScheduled Review.
3. **بلا بوابات رسمية** — مرفوض: §18.3 صريح — FAILED القائم وحده لا يوفي الأربع.

## القرار المقترح (Proposed Decision)

بوابات **التناسب-الرباعية**: PASS · PASS WITH WARNINGS (Medium/High — Planned/Scheduled) · BLOCKED (Critical أو Lockfile غير متوافق) · FAILED (فشل اختبارات/بناء) — المطابقة للشدة الخماسية (ADR-11219) — والامتبار الجديد لci.yml (خط الفحص) بقرار معتمد بعد البوابة (المتطلب 8: لا تسريب Credentials قيد دائم) — التفصيل: [DEP-015](../engineering/development-environment/dependencies/ci-dependency-quality-gates.md).

## العواقب (Consequences)

إيجابية: قواعد حظر موثقة ومتناسبة — لا حظر ظالم. سلبية: بوابات رسمية على الورق — تفعيلها بقرار الأداة.

## المخاطر (Risks)

Vulnerable Dependency (**Critical — §25**) — قاعدة BLOCKED تعالج بعد الاعتماد.

## الأثر الأمني (Security Impact)

Critical → BLOCKED آلياً — متسق مع §11.3.

## الأثر التشغيلي (Operational Impact)

ci.yml القائم كما هو — الامتداد بقرار CON-014.

## الأثر على الاختبار (Testing Impact)

Tests مرحلة المسار الحالية — فشلها FAILED فوراً.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §27). — التفصيل: [DEP-015](../engineering/development-environment/dependencies/ci-dependency-quality-gates.md).
