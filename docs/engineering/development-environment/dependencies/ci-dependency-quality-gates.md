# بوابات جودة الاعتماديات بالCI — CI Dependency Quality Gates

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | بوابات CI (DEP-015 — الخرج DEP-D15 · §18) |
| **معرف الوثيقة** | MVB-PH11.1.10-DEP-015 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.10 — ضمن 11.1 |

## الغرض

توثيق تحقق CI من سلامة الاعتماديات (§18) — المسار العشري والمتطلبات الثمانية وبوابات الجودة الأربع — بجرد فعلي للخط القائم وفجوته.

## النطاق

المسار · المتطلبات · البوابات · الجسد.

## التفاصيل التقنية

### 1) مسار CI المقترح (§18.1 — العشري)

Pull Request → Manifest Validation → Lockfile Validation → Reproducible Install → Dependency Security Scan → License Review → Tests → Build Validation → SBOM Generation → Quality Gate — والجسد يوفي المراحل المنفذة فعلاً: Manifest/Lockfile Validation + Reproducible Install (**"pnpm install --frozen-lockfile" حرفياً — REP-006 قاعدة 6**) + Tests (format:check · lint · test عبر turbo) + pnpm/action-setup من packageManager — وSecurity Scan وLicense Review وSBOM **فجوات بقرار** (§26: تشغيل Security Scans ونشر SBOM محظور).

### 2) متطلبات CI (§18.2 — الثمانية)

| المتطلب | الحالة |
|---|---|
| تثبيت الاعتماديات من Lockfiles | منفذ — frozen-lockfile |
| منع التعديلات غير المتوافقة بالLockfiles | منفذ — prefer-frozen-lockfile=true |
| اكتشاف الثغرات | **فجوة** — بقرار ADR-11219/11224 |
| مراجعة تراخيص الحزم | **فجوة** — بقرار |
| فحص الاعتماديات الجديدة | معيار §9 — لا إضافات |
| حفظ تقارير الفحص | مستقبلي — مع الأداة |
| قواعد إيقاف أو تحذير Pipeline | منفذة جزئياً — فشل الاختبارات يوقف ci.yml |
| عدم تسريب Registry Credentials | منفذ — CI بلا أسرار (سلاسل CFG/CON) |

### 3) بوابات الجودة (§18.3 — الأربع)

**PASS · PASS WITH WARNINGS · BLOCKED · FAILED** — والحرفية: **"يجب أن تكون قواعد الحظر واضحة ومتناسبة مع مستوى الخطر"** — والحالة القائمة: ci.yml يفشل عند أي فشل اختبار/فحص (FAILED/BLOCKED نمطاً) — والبوابات الأربع الرسمية تُصاغ بقرار ADR-11224 عند إضافة فحوص الأمن (Critical → BLOCKED · Medium/High → PASS WITH WARNINGS نمط مقترح معلق).

### 4) الاستراتيجية المستهدفة

الخط القائم (الجرد + frozen + الاختبارات) نمطاً معتمداً — وامتداده (فحص أمني · تراخيص · SBOM · بوابات رسمية) بقرارات ADR-11219/11224 — وبلا إعداد Dependabot/Renovate الآن (§26) — وCI Integration (DEP-001 الأهداف) تتحقق تدرجياً.

## الاعتماديات

[lockfile-governance-policy.md](lockfile-governance-policy.md) — DEP-006 · [vulnerability-scanning-strategy.md](vulnerability-scanning-strategy.md) — DEP-009 · [sbom-generation-specification.md](sbom-generation-specification.md) — DEP-011 · قرار ADR-11224.

## معايير القبول

AC-13 (تحديد CI Security Gates) — المسار والمتطلبات والبوابات الأربع بالجسد.

## المراجع

- [../../../../.github/workflows/ci.yml](../../../../.github/workflows/ci.yml) — الخط المعتمد · [ci-integration-proposal.md](../containers/ci-integration-proposal.md) — CON-014 · [dependency-readiness-report.md](dependency-readiness-report.md) — بند §27 (مراجعة CI Quality Gates).
