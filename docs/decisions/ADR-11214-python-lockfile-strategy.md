# ADR-11214: استراتيجية قفل Python (Python Lockfile Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11214 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) — **حالة §22 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.10 — ضمن 11.1 |

## السياق (Context)

§8.1: **"Python → Depends on Selected Tool"** — و§8.3 التثبيت المتسق "قدر الإمكان عبر Workstations وCI" — والجسد: pnpm-lock.yaml معتمد JS (2946 سطراً) و**Python بلا lockfile** (pyproject وحدها — الفجوة الموثقة — وvenv بيئي غير قابل للنسخ) — و§6.3 الحرفية: **"عدم الجمع بين عدة أنظمة Locking دون سبب"** — و§26: إنشاء Lockfiles وتثبيت المدير محظور.

## بيان المشكلة (Problem)

أي استراتيجية قفل Python تُعتمد لتقفيل الفجوة؟

## محددات القرار (Decision Drivers)

"Depends on Selected Tool" (ترابط بADR-11212) · الحرفية (لا مزج) · Critical الحرفي (Reproducible) · الجسد بلا lockfile · §26.

## البدائل (Options)

1. **إنشاء requirements/*.txt يدوياً الآن** — مرفوض: §26 (إنشاء Lockfiles محظور) + الجمع مع lockfile مستقبلي بلا مبرر (§6.3).
2. **lockfile أداة خارجية قبل اختيار الأداة** — مرفوض: الترابط الحرفي (Depends on Selected Tool — ADR-11212 أولاً).
3. **ترك الفجوة للأبد** — مرفوض: Critical صريح — Inconsistent Environments High.

## القرار المقترح (Proposed Decision)

استراتيجية **قفل-مرتبط-بالأداة**: Python Lockfile يُنشئ بأداة القرار ADR-11212 (بعد اعتمادها بالبوابة) — أسلوب واحد متسق (§6.3) — يخضع متطلبات §8.2 السبعة ذاتها (Git · أداة الحزمة · مراجعة · صارم CI · الوسيطة) — والفجوة الموثقة حالياً مقبولة مؤقتاً (pyproject + venv + CI بثبات قائم) — التفصيل: [DEP-006](../engineering/development-environment/dependencies/lockfile-governance-policy.md).

## العواقب (Consequences)

إيجابية: مسار تففيل واضح بلا ازدواج. سلبية: إعادة إنتاج Python جزئية — مؤقتاً وبقرار.

## المخاطر (Risks)

Inconsistent Environments (High — §25) — هذا القرار جوهر المعالجة.

## الأثر الأمني (Security Impact)

القفل يثبت الوسيطة ويمنع تبديلها — قبل أداة الفحص (ADR-11219).

## الأثر التشغيلي (Operational Impact)

CI القائم يعمل — امتداد البوابة Python بقرار.

## الأثر على الاختبار (Testing Impact)

:memory: + venv الحالي — بلا أثر فوري.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §27). — التفصيل: [DEP-006](../engineering/development-environment/dependencies/lockfile-governance-policy.md).
