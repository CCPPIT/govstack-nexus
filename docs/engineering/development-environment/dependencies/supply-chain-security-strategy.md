# استراتيجية أمن سلسلة التوريد — Software Supply Chain Security Strategy

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | أمن سلسلة التوريد (DEP-008 — الخرج DEP-D08 · §10) |
| **معرف الوثيقة** | MVB-PH11.1.10-DEP-008 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.10 — ضمن 11.1 |

## الغرض

توثيق أمن سلسلة التوريد (§10) — نطاقها الثماني ومعماريتها والتهديدات الثمانية والضوابط العشرة — بجرد فعلي للضوابط المنفذة.

## النطاق

النطاق · المعمارية · التهديدات · الضوابط · الجسد.

## التفاصيل التقنية

### 1) نطاق السلسلة (§10 — الثماني)

Source Code · Third-Party Packages · Package Registries · Build Tools · Container Base Images · Build Pipelines · Artifacts · Software Releases — والجسد الحالي: شيفرة المصدر + الحزم (pnpm/pyproject) + السجل العام + أدوات البناء (turbo/next/Dockerfiles المعلنة) + خط ci.yml — وArtifacts وReleases مستقبلية (بلا نشر).

### 2) معمارية السلسلة (§10.1 — الثمانية)

Source Code → Dependency Manifests → Package Registries → Dependency Resolution → Build Process → Security Scanning → Software Artifacts → Release Validation → Distribution — والجسد يصل فعلياً حتى Dependency Resolution (القفل) وBuild Process (turbo/Dockerfiles) — وSecurity Scanning فجوة بقرار (§26: تشغيل Security Scans محظور) — والبقية مستقبلية بنشراً.

### 3) التهديدات الثمانية (§10.2)

Typosquatting (اسم مشابه) · Dependency Confusion (خلط داخلي/خارجي) · Malicious Package (شيفرة ضارة) · Account Compromise (اختراق ناشر) · Compromised Release (إصدار مخترق) · Vulnerable Dependency (ثغرة) · Build Tampering (تلاعب بالبناء) · Registry Risk (مخاطر المستودع) — والحماية القائمة: أسماء @nexus/* داخلية (نطاق scoped يقلل Confusion) + القفل المحسوم + pre-commit محلي.

### 4) الضوابط العشرة (§10.3) مقابل الجسد

| الضابط | الحالة |
|---|---|
| استخدام Registries موثوقة | منفذ — السجل العام الافتراضي بلا تجاوزات (.npmrc بلا registry=) |
| مراجعة أسماء الحزم قبل الإضافة | معيار §9 — لا إضافات |
| حماية الحسابات والصلاحيات | معيار مؤسسي — لا نشر حالياً |
| استخدام Lockfiles | منفذ — القفل المعتمد |
| فحص الاعتماديات | **فجوة** — بقرار ADR-11219 (§26) |
| مراجعة Changesets | قاعدة تغيير — لا تغييرات |
| CI Security Checks | **فجوة** — ci.yml بلا فحوص أمنية (بقرار §26) |
| فحص Container Images | مستقبلي — بقرار (§26: تشغيل Scans محظور) |
| مراقبة الثغرات الجديدة | بقرار — الأدوات المرشحة DEP-009 |
| توثيق مصدر المكونات المهمة | منفذ — سلاسل REP/BE موثقة عربياً |

— وSupply Chain Compromise (**Critical — §25**) — Security Controls معالج بالطبقات المنفذة والبقية بقرارات — والحالة الوضعية: **Security Scanning Setup: NOT AUTHORIZED** (§26 حرفياً) — "لا تعتبر أي أداة مثبتة أو أي فحص أمني ناجحاً بمجرد إدراجه في هذه الوثيقة" (§24).

## الاعتماديات

[vulnerability-scanning-strategy.md](vulnerability-scanning-strategy.md) — DEP-009 · [dependency-approval-checklist.md](dependency-approval-checklist.md) — DEP-007 · [ci-dependency-quality-gates.md](ci-dependency-quality-gates.md) — DEP-015 · قرار ADR-11225.

## معايير القبول

AC-07 (تحديد Supply Chain Security Controls) — الثمانية والتهديدات والضوابط بالجسد.

## المراجع

- [../../../../.npmrc](../../../../.npmrc) — بلا تجاوز سجل · [../containers/container-security-specification.md](../containers/security-checklist.md) — سلف الحاويات · [dependency-readiness-report.md](dependency-readiness-report.md) — Critical.
