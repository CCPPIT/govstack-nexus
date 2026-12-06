# معمارية إدارة الاعتماديات — Dependency Management Architecture

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | معمارية الاعتماديات (DEP-001 — الخرج DEP-D01 · §1..§4 و§20) |
| **معرف الوثيقة** | MVB-PH11.1.10-DEP-001 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.10 — ضمن 11.1 |

## الغرض

توثيق معمارية إدارة الاعتماديات وسلسلة التوريد (§1..§4 و§20) — والمبدأ الحاكم: **"Every Dependency Must Be Justified, Versioned, Auditable, and Security-Assessed."** — بجرد فعلي للمنظومة القائمة.

## النطاق

التحكم الاثنا عشر · الأنواع الثمانية · المعمارية الثنائية · المبادئ الثمانية · الأدوار الستة.

## التفاصيل التقنية

### 1) التحكم المطلوب (§1 — الاثنا عشر)

اختيار المكتبات · تقييم موثوقيتها · تثبيت إصداراتها · إدارة المباشرة وغير المباشرة · إنشاء Lockfiles · تحديث الحزم · اكتشاف الثغرات · فحص التراخيص · اكتشاف غير المستخدمة · مراقبة سلسلة التوريد · توثيق المكونات · ضمان إعادة البناء — والجسد يوفي عدداً منها فعلاً: Lockfile pnpm معتمد (REP-006) · التثبيت الصارم CI · التوثيق العربي لكل إعداد — والبقية (الفحوص · SBOM · التحديثات) بقرارات معتمدة.

### 2) أنواع الاعتماديات (§3.2 — الثمانية)

Direct (React) · Transitive (مكتبة تعتمد عليها React ecosystem) · Development (ESLint) · Production (Django) · Optional (Redis Client) · Peer (React Peer Dependency) · Platform (Native Binary) · Build (Build Tool) — والجسد يطبقها: root devDeps ×3 (turbo/prettier/vitest — Development) · web deps ×9 (next/react/react-dom + workspace @nexus ×6 — Direct) · @nexus/eslint-config (Development) — و**"قد تتضمن الحزمة الواحدة عشرات الاعتماديات غير المباشرة، ولذلك لا يكفي فحص الحزم التي أضفناها مباشرة"** (§3.3 — pnpm-lock يحسم الشجرة كاملة).

### 3) المعمارية الثنائية (§4.1)

**JavaScript Ecosystem** (pnpm → package.json → pnpm-lock.yaml) و**Python Ecosystem** (Python Tooling → pyproject.toml → Python Lockfile) → **Dependency Inventory** → (Security · Licensing · Updates) → **Supply Chain Audit** → **SBOM** — والجسد: الفرع الأيسر منفذ كلياً (11 package.json + قفل 2946 سطراً lockfileVersion '9.0') والفرع الأيمن نصفه (pyproject بلا Python Lockfile — فجوة §8.1 الموثقة بقرار ADR-11214) — والمخزون والأمن والتراخيص بقراراتها.

### 4) المبادئ المعمارية (§4.2 — الثمانية) مقابل الجسد

| المبدأ | الحالة |
|---|---|
| فصل إدارة JavaScript عن Python | منفذ — pnpm لا يدير Python وpip لا يدير JS |
| عدم استخدام pnpm لإدارة Python Packages | منفذ — pyproject/pytest مسار مستقل |
| عدم تثبيت الاعتماديات بصورة عشوائية | منفذ — كل حزمة بقرار معتمد سلفاً |
| اعتماد Lockfiles | منفذ JS — pnpm-lock.yaml معتمد |
| Dependency Review قبل التحديثات | قاعدة تغيير — لا تحديثات الآن (§26) |
| مراقبة الاعتماديات غير المباشرة | القفل يحسمها — الرصد بقرار |
| منع إضافة حزم غير ضرورية | منفذ — Unnecessary Services (سلفاً) |
| توثيق أسباب الاعتماد | منفذ — تعليقات pnpm-workspace/.npmrc + سلاسل REP |

### 5) أدوار الحوكمة (§20 — الستة)

Developer (اقتراح وإضافة) · Technical Lead (الحاجة والتوافق) · Architecture Reviewer (الجوهرية) · Security Reviewer (المخاطر) · License Reviewer (التراخيص) · Release Manager (قبل الإصدار) — والحرفية: **"في الفرق الصغيرة يمكن أن يؤدي الشخص نفسه أكثر من دور، لكن يجب ألا تختفي مسؤولية المراجعة والتوثيق"** — قيد دائم على أي اعتماد جديد.

### 6) الحالة الوضعية (§26 حصراً)

**Status: PROPOSED — PENDING APPROVAL (بوابة §27)** · **Implementation: NOT STARTED** · **Dependency Installation: NOT AUTHORIZED** · **Lockfile Changes: NOT AUTHORIZED** · **Security Scanning Setup: NOT AUTHORIZED** — و"لا تعتبر أي أداة مثبتة أو أي فحص أمني ناجحاً بمجرد إدراجه في هذه الوثيقة" (§24 حرفياً).

## الاعتماديات

[javascript-dependency-strategy.md](javascript-dependency-strategy.md) — DEP-002 · [python-dependency-strategy.md](python-dependency-strategy.md) — DEP-003 · [../configuration/configuration-architecture.md](../configuration/configuration-architecture.md) — CFG-001.

## معايير القبول

AC-01 (توثيق Dependency Architecture) — الثنائية والمبادئ والأنواع بالجسد.

## المراجع

- [dependency-readiness-report.md](dependency-readiness-report.md) — DEP-018 · [../configuration/configuration-readiness-report.md](../configuration/configuration-readiness-report.md) — السلف.
