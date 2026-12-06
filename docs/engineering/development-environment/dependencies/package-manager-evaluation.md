# تقييم مديري الحزم — Package Manager Evaluation

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | تقييم المديرين (DEP-004 — الخرج DEP-D04 · §5 و§6.1..6.2) |
| **معرف الوثيقة** | MVB-PH11.1.10-DEP-004 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.10 — ضمن 11.1 |

## الغرض

توثيق تقييم مديري الحزم للنظامين — JavaScript (pnpm) وPython (المرشحون) — بالحرفية: **"لا يتم اعتماد أداة نهائية قبل تقييم توافقها مع Python Runtime وDjango وWindows Workflow"** — بجرد فعلي للحالة المعتمدة.

## النطاق

JavaScript المعتمد · Python المرشحون بالمصفوفة · الحكم.

## التفاصيل التقنية

### 1) JavaScript — pnpm (المعتمد)

pnpm معتمد سلفاً بقرار REP-005 (المرحلة 10) ومثبت بالجسد فعلاً: packageManager pnpm@9.15.9 · .npmrc بالثلاثية الآمنة · القفل معتمد REP-006 · CI مثبت بpnpm/action-setup@v4 من packageManager — وتقييم هذه المرحلة يؤكد التوافق: Monorepo ✓ · Lockfile ✓ · Reproducible ✓ (frozen) · CI ✓ — **النتيجة: معتمد-سلفاً (لا إعادة اعتماد هنا)**.

### 2) Python — المصفوفة التقييمية (§6.1..6.2)

| الأداة | Lockfile Support | Reproducible | Windows | Django Compat | CI/Docker | الحكم |
|---|---|---|---|---|---|---|
| pip + venv (القائم) | Standard (بلا lockfile أصلي) | جزئي (pyproject + venv) | ✓ منفذ | ✓ منفذ | ✓ | الأساس الفعلي — بلا أداة locking |
| pip-tools | Requirements Locking ✓ | ✓ (compilation) | ✓ | ✓ | ✓ | مرشح — **Candidate** حرفياً |
| Poetry | ✓ native | ✓ | تقييم Windows Workflow مطلوب | ✓ | ✓ | مرشح — **Candidate** حرفياً |
| uv | ✓ سريع | ✓ | تقييم Windows Workflow مطلوب | ✓ | ✓ | مرشح — **Candidate** حرفياً |

**"لا يتم اعتماد أداة نهائية قبل تقييم توافقها مع Python Runtime وDjango وWindows Workflow"** — والحكم: **معلق بالبوابة §27** — أي اعتماد بقرار ADR-11212 بعد التقييم الفعلي (§26: التثبيت محظور).

### 3) معايير الحسم (§6.2 — الأربعة الحرجة)

Reproducible Installation (**Critical**) · Dependency Resolution (**Critical**) · Django Compatibility (**Critical**) — والبقية High/Medium — وأي أداة تُفحص بالتسعة كاملة قبل القرار — ولا "تجريبية بالتشغيل" قبل الاعتماد (§26).

### 4) قاعدة الاتساق (§6.3)

**"عدم الجمع بين عدة أنظمة Locking دون سبب"** — القرار المستقبلي: أسلوب locking واحد متسق — أداة واحدة وlockfile واحد — لا مزج requirements/*.txt مع lockfile أداة خارجية إلا بقرار يبرر الجمع.

## الاعتماديات

[python-dependency-strategy.md](python-dependency-strategy.md) — DEP-003 · [lockfile-governance-policy.md](lockfile-governance-policy.md) — DEP-006 · قرار ADR-11212/11214.

## معايير القبول

AC-03 (تقييم Python Package Managers) — المصفوفة والحكم المعلق.

## المراجع

- [../backend/python-runtime-specification.md](../backend/python-runtime-specification.md) — BE · [dependency-readiness-report.md](dependency-readiness-report.md) — بند §27 (تقييم Python Dependency Manager).
