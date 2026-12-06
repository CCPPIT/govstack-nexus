# مواصفات هندسة البناء — Build Engineering Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | هندسة البناء (D-111502 — §6) |
| **معرف الوثيقة** | MVB-PH11.1.15-D-111502 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.15 — ضمن 11.1 |

## الغرض

توثيق عملية البناء الموحدة القابلة للتكرار (§6) — **"يجب تصميم عملية Build بحيث تنتج مخرجات موحدة وقابلة للتكرار"** — بجرد فعلي.

## النطاق

المكونات المستهدفة · التحقق الثماني · إعادة الإنتاج السباعية.

## التفاصيل التقنية

### 1) المكونات المستهدفة (§6.1) والجسد

**Frontend Build** (Next.js Application · React Components · Static Assets · Server Artifacts) · **Backend Build** (Django Package أو Deployment Image · Python Dependencies · Configuration References · Runtime Requirements) · **Shared Components** (Shared Types · API Contracts · UI Packages · Design System Packages · Internal Libraries) — **والجسد الحي الغني**: البناء منفذ فعلاً (pnpm build عبر turbo — الحزم المشتركة ×3 — وBuild Validation بالCI "pnpm --filter @nexus/web build") والصور معرفة فعلاً (web.Dockerfile node:20-alpine · backend.Dockerfile python:3.12-slim — سلف الحاويات المجمدة).

### 2) متطلبات التحقق (§6.2 — الثمانية)

Build Must Complete Successfully · Type Checking Must Pass · Required Tests Must Pass · Dependencies Must Be Resolved · Build Configuration Must Be Valid · **"No Unapproved Secrets in Build Artifacts"** · **"Artifact Metadata Must Be Generated"** · **"Build Results Must Be Traceable"** — والجسد: الثلاثة الأولى منفذة فعلاً بالCI (build · typecheck · pytest+vitest) وبلا أسرار (فاحصات مستمرة).

### 3) إعادة إنتاج البناء (§6.3 — السبعة) والحرفية الحاكمة

Lockfile Integrity (**القفل المجمد فعلاً** — pnpm-lock 2946 سطراً — REP-006) · Controlled Runtime Versions (**node:20 + python:3.12-slim + packageManager pnpm@9.15.9 مثبتة فعلاً**) · Stable Build Dependencies · Consistent Build Configuration · Controlled Build Environment · Documented Build Inputs · Build Provenance — **والحرفية الحاكمة: "يجب عدم افتراض أن جميع Builds ستكون متطابقة على مستوى Binary Hash دون تحديد ما إذا كانت الأدوات تدعم Reproducible Builds فعلياً"** — و§27 سلفاً (القيم الفعلية بعد القياس).

## الاعتماديات

[unified-test-execution.md](../testing/automation/unified-test-execution.md) — D-111402 السلفي · [../../../../../infrastructure/docker/web.Dockerfile](../../../../infrastructure/docker/web.Dockerfile) — الحي المجمد · قرار ADR-111503/111504.

## معايير القبول

AC-04 (توثيق Build Engineering Strategy) — المكونات والثماني والسبع بالحرفية.

## المراجع

- [../../../../../infrastructure/docker/backend.Dockerfile](../../../../infrastructure/docker/backend.Dockerfile) — الحي المجمد · [artifact-management.md](artifact-management.md) — D-111503 · قرار ADR-111503/111504.
