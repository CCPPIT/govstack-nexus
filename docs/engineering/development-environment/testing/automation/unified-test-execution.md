# مواصفة التشغيل الموحد للاختبارات — Unified Test Execution Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | التشغيل الموحد (D-111402 — §4) |
| **معرف الوثيقة** | MVB-PH11.1.14-D-111402 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.14 — ضمن 11.1 |

## الغرض

توثيق الطريقة الموحدة لتشغيل الاختبارات من المصادر الخمسة (§4.1: Developer Workstation · Frontend Workspace · Backend Workspace · Root Repository · CI Environment) — والحرفية الحاكمة: **"يجب ألا تعتمد أتمتة الاختبارات على وجود المطور داخل مجلد محدد أو على تشغيل مجموعة أوامر يدوياً بصورة غير موثقة"** — بجرد فعلي.

## النطاق

الطبقات السبع · استراتيجية الأوامر · الجرد الحي.

## التفاصيل التقنية

### 1) طبقات التنفيذ (§4.2 — السبع)

Root Test Orchestrator (تنسيق التشغيل) · Frontend Test Runner · Backend Test Runner · API Test Runner · E2E Test Runner · Report Aggregator · CI Orchestrator — **"الجسد الحي المنفذ": Root Orchestrator فعلي (turbo run test عبر package.json) + Frontend Runner فعلي (vitest ×3 حزم) + Backend Runner فعلي (pytest — ci.yml:47 وbackend:test) — والبقية (API/E2E Runners · Report Aggregator) بقرارات أدواتها**.

### 2) استراتيجية الأوامر (§4.3) والحرفية الحاكمة

**"الأوامر التالية أمثلة تصميمية، وليست أوامر موجودة أو تم التحقق من صلاحيتها في المستودع"** — و**"لا يجوز افتراض أن جميع هذه الأوامر قابلة للتنفيذ حالياً"** — **والجرد الفعلي المثبت بالفاحص**: ✓ قابلة فعلاً: `pnpm test` (turbo) · `pnpm backend:test` · `pytest` (testpaths=tests) — ✗ غير قابلة فعلاً: `pnpm --filter web test` (بلا test script بapps/web) · `pnpm --filter web test:coverage` · `pytest --cov` (بلا Coverage.py) · `pytest tests/integration/` (README placeholder حصراً) · `pnpm --filter web test:e2e` (غير موجود) — **والحرفية الختامية: "يجب تحديد أسماء الأوامر النهائية بعد فحص ملفات المشروع، وتوحيد تعريفها في package.json وpyproject.toml أو آلية Orchestration مناسبة"** (بقرار معتمد — §26: تعديل الملفين محظور).

## الاعتماديات

[frontend-test-automation.md](frontend-test-automation.md) — D-111403 · [backend-test-automation.md](backend-test-automation.md) — D-111404 · [../../../../../package.json](../../../../../package.json) — الحي · قرار ADR-111401.

## معايير القبول

AC-08 (توثيق Unified Test Execution) — المصادر الخمسة والطبقات السبع والجرد الثنائي (قابلة/غير قابلة) بالحرفية.

## المراجع

- [../../../../../apps/backend/pyproject.toml](../../../../../apps/backend/pyproject.toml) — testpaths الحي · [phase-readiness-report.md](../integration/phase-readiness-report.md) نمط الجرد · قرار ADR-111401.
