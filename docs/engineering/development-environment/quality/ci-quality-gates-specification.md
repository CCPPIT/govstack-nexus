# مواصفة بوابات جودة CI — CI Quality Gates Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | بوابات CI (CQ-008 — الخرج D-111108 · §10) |
| **معرف الوثيقة** | MVB-PH11.1.11-CQ-008 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §22) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.11 — ضمن 11.1 |

## الغرض

توثيق بوابات الجودة العشر وسير CI وسياسة الفشل (§10) — بجرد فعلي للبوابات المنفذة والفجوات.

## النطاق

البوابات العشر · السير · سياسة الفشل السباعية · الجسد.

## التفاصيل التقنية

### 1) البوابات العشر (§10.1 — بالجرد الفعلي)

| Gate | Validation | الجسد |
|---|---|---|
| QG-01 | Formatting Check | **منفذ** — ci.yml: ruff format --check . + pnpm format:check |
| QG-02 | Linting | **منفذ** — ci.yml: ruff check . + pnpm lint (turbo/eslint) |
| QG-03 | Type Checking | **جزئي** — tsc عبر turbo scripts (typecheck قائم) — بلا خط CI (فجوة بقرار ADR-111111) |
| QG-04 | Unit Tests | **منفذ** — ci.yml: pytest tests/unit -q + pnpm test (vitest) |
| QG-05 | Integration Tests where applicable | مستقبلي — بقرار (المرحلة 11.1.12 القادمة تصميمها) |
| QG-06 | Security Scanning | **فجوة** — صفر أدوات (CQ-006 — بقرار ADR-111107) |
| QG-07 | Secret Scanning | **فجوة** — بقرار ADR-111108 |
| QG-08 | Dependency Audit | **فجوة** — سلف DEP-009 (بقرار 11.1.10) |
| QG-09 | Architecture Boundary Checks | **منفذ فعلياً** — فاحصا layers وmodule-graph + test_layer_boundaries/test_module_graph حي |
| QG-10 | Build Validation | **منفذ جزئياً** — manage.py check بالCI + build عبر turbo scripts (لا build بالCI بعد — بقرار) |

### 2) سير CI المقترح (§10.2)

Pull Request Created → Checkout → **Install Locked Dependencies** → Formatting Validation → Linting → Type Checking → Security Scanning → Automated Tests → Build Validation → Quality Gates Passed? → (Yes) Review and Merge / (No) Block Merge and Report Findings — والحرفيتان: **"يجب أن تكون CI قابلة لإعادة الإنتاج، وأن تستخدم Lockfiles المعتمدة، وألا تطبع الأسرار ضمن Logs"** — والجسد المنفذ: frozen-lockfile حرفياً + بلا أسرار بالCI (سلاسل CFG/DEP) — وBlock and Report نمط فشل ci.yml الحالي.

### 3) سياسة الفشل (§10.3 — السباعية)

1. تحديد الأداة التي فشلت. 2. تسجيل الخطأ وموقعه. 3. تصنيف مستوى الخطورة. 4. إصلاح السبب الجذري. 5. إعادة تشغيل الفحوصات. 6. توثيق الاستثناء إذا كان ضرورياً. 7. **منع تجاوز الفحص دون موافقة مخولة** — والقاعدة السابعة مطلقة (لا تخطي بلا إذن) — وAC-17 (آلية إدارة الاستثناءات) توثق عبر القاعدتين 6-7 والسجل المركزي.

### 4) الاستراتيجية المستهدفة

البوابات المنفذة الأربع (QG-01/02/04/09) معياراً ثابتاً — والفجوات الثلاث الأمنية (06/07/08) بقرارات أدواتها — وQG-03 (خط typecheck بالCI) وQG-10 (build validation) بقرار ADR-111111 — وبلا تعديل GitHub Actions الآن (§20) — والبوابات الأربع الرسمية (PASS · PASS WITH WARNINGS · BLOCKED · FAILED) سلف DEP-015 الموازية.

## الاعتماديات

[security-scanning-strategy.md](security-scanning-strategy.md) — CQ-006 · [../dependencies/ci-dependency-quality-gates.md](../dependencies/ci-dependency-quality-gates.md) — DEP-015 · [../containers/ci-integration-proposal.md](../containers/ci-integration-proposal.md) — CON-014 · قرار ADR-111111.

## معايير القبول

AC-12 (تحديد CI Quality Gates) — العشر بالجرد والسباعية والحرفيات.

## المراجع

- [../../../../.github/workflows/ci.yml](../../../../.github/workflows/ci.yml) — الخط الحي · [phase-readiness-report.md](phase-readiness-report.md) — Slow CI Pipeline (§19) · قرار ADR-111111.
