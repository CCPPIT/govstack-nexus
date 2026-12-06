# سياسة بوابات الجودة — Quality Gates Policy

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | بوابات الجودة (D-111409 — §12) |
| **معرف الوثيقة** | MVB-PH11.1.14-D-111409 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.14 — ضمن 11.1 |

## الغرض

توثيق هندسة بوابات الجودة (§12) — **"Quality Gate هي مجموعة شروط يجب اجتيازها قبل السماح بانتقال التغيير إلى المرحلة التالية"** — بجرد فعلي.

## النطاق

المصفوفة الاثنا عشرية · حوكمة التغطية الستية · الحرفية الحاكمة.

## التفاصيل التقنية

### 1) مصفوفة البوابات (§12.2 — QG-001..012)

| Gate | Condition | Failure Action |
|---|---|---|
| QG-001 | Formatting Validation | **Block** |
| QG-002 | Lint Validation | **Block** |
| QG-003 | Type Validation | **Block** |
| QG-004 | Unit Tests | **Block** |
| QG-005 | Integration Tests | **Block** |
| QG-006 | API Contract Validation | **Block** |
| QG-007 | Critical E2E Tests | **Block** |
| QG-008 | Secret Scanning | **Block** |
| QG-009 | Security Policy Validation | **Block** |
| QG-010 | Coverage Policy | **Evaluate** |
| QG-011 | Dependency Policy | **Block when policy violation** |
| QG-012 | Required Reviews | **Block** |

— **والجسد الحي نمطاً**: QG-001..004 منفذة فعلاً بci.yml (format:check · lint · typecheck · pytest+vitest — Block بالفشل) — والبقية بأدواتها المعتمدة (نمط QG-01..10 السلفي — D-111204 سلفاً — لا تعارض: هذه الـ12 أتمتة تفصيلية للمسار).

### 2) حوكمة التغطية (§12.3 — الستية)

قياس التغطية الحالية → تحديد المناطق الحرجة → تحديد Coverage Baseline → **"منع انخفاض التغطية دون مبرر"** → **"رفع المعايير تدريجياً"** → **"التركيز على جودة الاختبارات وليس النسبة وحدها"** — **والحرفية الحاكمة: "Code Coverage لا تثبت صحة النظام، ولا تعني أن جميع حالات الاستخدام قد تم اختبارها"** — والتمييز الخماسي (Line · Branch · Function · Statement · Mutation Results) — **متسقة حرفياً مع سلف CQ-010/D-111211 (Baseline أولاً — لا نسب اعتباطية — قياس بقرار)** — لا flip.

### 3) شروط البوابة النموذجية (§12.1 — الستة)

لا أخطاء TypeScript مانعة · الاختبارات المطلوبة ناجحة · لا ثغرات حرجة غير معالجة وفق السياسة · Contract صالح · لا أسرار مكشوفة · لا مخالفة لEngineering Standards.

## الاعتماديات

[ci-quality-gates-specification.md](../../quality/ci-quality-gates-specification.md) — QG السلفي · [../quality/test-coverage-governance.md](../../quality/test-coverage-governance.md) — CQ-010 · قرار ADR-111409/111410.

## معايير القبول

AC-10 (تحديد Quality Gates) — الاثنا عشر بأفعالها الحرفية · AC-11 (توثيق Coverage Governance) — الستية والحرفية.

## المراجع

- [../../../../../.github/workflows/ci.yml](../../../../../.github/workflows/ci.yml) — QG-001..004 الحية · [pipeline-performance.md](pipeline-performance.md) — D-111415 · قرار ADR-111409/111410.
