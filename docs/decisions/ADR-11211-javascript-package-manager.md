# ADR-11211: مدير حزم JavaScript (JavaScript Package Manager)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11211 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) — **حالة §22 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.10 — ضمن 11.1 |

## السياق (Context)

§5: **"Proposed Technology: pnpm"** والمسؤوليات الثمانية وسياسة التثبيت الخماسية ("استخدام `pnpm install --frozen-lockfile` في CI") — والجسد المعتمد سلفاً: packageManager `pnpm@9.15.9` + .npmrc (prefer-frozen-lockfile=true — ROOT-010) + القفل المعتمد REP-006 + ci.yml ينفذ frozen حرفياً — و§26: تعديل package.json وتثبيت Node.js Packages محظور.

## بيان المشكلة (Problem)

أي مدير حزم JavaScript يُعتمد رسمياً لحوكمة هذه المرحلة؟

## محددات القرار (Decision Drivers)

REP-005 المعتمد (بلا flip) · القفل القائم 2946 سطراً · §5.6 الخماسية المنفذة · 11 package.json بالworkspace · §26.

## البدائل (Options)

1. **npm/Yarn بدل pnpm** — مرفوض: يهدم REP-005 والقفل والثلاثية القائمة — لا مبرر.
2. **تثبيت مكملات pnpm (pnpm>=10) الآن** — مرفوض: §26 (لا تحديث اعتماديات ولا تعديل package.json).
3. **بلا حوكمة workspace** — مرفوض: §5.3 صريح — التشتت يعارض "One Project".

## القرار المقترح (Proposed Decision)

اعتماد **pnpm** مديراً رسمياً لحزم JavaScript/TypeScript — تأكيداً للمعتمد-سلفاً REP-005 (pnpm@9.15.9 محدد بpackageManager) — بسياسة §5.6 الخماسية القائمة (القفل · frozen CI · مراجعة التغييرات · منع التحرير اليدوي · اتساق dev/CI) — التفصيل: [DEP-002](../engineering/development-environment/dependencies/javascript-dependency-strategy.md).

## العواقب (Consequences)

إيجابية: لا هجرة — القفل والثلاثية معتمدة نمطاً. سلبية: مثبتة بإصدار واحد (9.15.9) — الترقية بقرار.

## المخاطر (Risks)

Version Drift (High — §25) — القفل والpackageManager يحدان.

## الأثر الأمني (Security Impact)

prefer-frozen-lockfile يمنع تبديل الحزم أثناء التثبيت.

## الأثر التشغيلي (Operational Impact)

السكربتات والCI القائمة كما هي — بلا انقطاع.

## الأثر على الاختبار (Testing Impact)

vitest عبر turbo بلا تغيير — الحزمة الحية 22 passed.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §27). — التفصيل: [DEP-002](../engineering/development-environment/dependencies/javascript-dependency-strategy.md).
