# سياسة حوكمة ملفات القفل — Lockfile Governance Policy

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | حوكمة القفل (DEP-006 — الخرج DEP-D06 · §8) |
| **معرف الوثيقة** | MVB-PH11.1.10-DEP-006 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.10 — ضمن 11.1 |

## الغرض

توثيق حوكمة Lockfiles (§8) — الاستراتيجية والمتطلبات السبعة والتثبيت المتسق — بجرد فعلي للقفل المعتمد والفجوة الموثقة.

## النطاق

الاستراتيجية · المتطلبات السبعة · إعادة الإنتاج · الفجوة.

## التفاصيل التقنية

### 1) استراتيجية القفل (§8.1)

Ecosystem → Lockfile: **pnpm → pnpm-lock.yaml** (معتمد) · **Python → Depends on Selected Tool** (معلق بالبوابة — قرار ADR-11214) — والجسد: pnpm-lock.yaml فعلي (2946 سطراً · lockfileVersion '9.0' · معتمد REP-006) · Python بلا lockfile (فجوة §8.1 — pyproject وحدها) — **Lockfile Changes: NOT AUTHORIZED** (§26 — لا إنشاء ولا تعديل).

### 2) المتطلبات السبعة (§8.2) مقابل الجسد

| المتطلب | الحالة |
|---|---|
| حفظ Lockfile داخل Git | منفذ — pnpm-lock.yaml بالمستودع (2946 سطراً) |
| تحديثه عبر أداة إدارة الحزم | منفذ — pnpm حصراً · format يستثني "!**/pnpm-lock.yaml" (لا تحرير يدوي) |
| مراجعة تغييرات Lockfile | قاعدة تغيير — لا تغييرات الآن (§26) |
| تثبيت صارم في CI | منفذ حرفياً — "pnpm install --frozen-lockfile" + prefer-frozen-lockfile=true |
| عدم تجاهل الاعتماديات غير المباشرة | منفذ — القفل يحسم الشجرة كاملة |
| تجنب التحديثات الشاملة غير المراجعة | قاعدة §14.3 — لا دفعات |
| توافق Lockfile مع ملف التعريف | منفذ — workspace apps/* + packages/* |

### 3) التثبيت المتسق (§8.3 — المسار الستاعي)

Source Repository → Dependency Manifest (package.json/pyproject) → Lockfile → Package Manager → Resolved Dependency Tree → **Consistent Environment** — والحرفية: "قدر الإمكان عبر Workstations وCI" — والجسد يوفيه JS كلياً: manifest + lockfile + frozen install + engines صارمة = بيئات متطابقة — وPython جزئياً (manifest + venv بلا قفل — الفجوة).

### 4) الاستراتيجية المستهدفة

نمط JS القائم يظل مرجعاً — وأي Python Lockfile يُنشأ بقرار ADR-11214 المعتمد (بعد اختيار الأداة — ADR-11212) ويخضع السبعة ذاتها — وتغيير القفل الحالي (رفع/إزالة/تحديث) بقرار تغيير معتمد — والفحص الآلي يجمّد 2946 سطراً.

## الاعتماديات

[javascript-dependency-strategy.md](javascript-dependency-strategy.md) — DEP-002 · [package-manager-evaluation.md](package-manager-evaluation.md) — DEP-004 · قرار ADR-11214/11216.

## معايير القبول

AC-04 (تحديد Lockfile Strategy) — الاستراتيجية والسبعة بالجسد والفجوة.

## المراجع

- [../../../../pnpm-lock.yaml](../../../../pnpm-lock.yaml) — القفل المعتمد · [../../../../.github/workflows/ci.yml](../../../../.github/workflows/ci.yml) — التثبيت الصارم · قرار ADR-11216.
