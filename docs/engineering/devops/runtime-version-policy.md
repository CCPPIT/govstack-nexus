# سياسة إصدارات بيئة التشغيل (Runtime Version Policy)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | سياسة إدارة إصدارات الأدوات وبيئات التشغيل |
| **معرف الوثيقة** | MVB-PH11-DEV-004 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11 |

## الغرض

سياسة موحدة لإدارة إصدارات الأدوات — **"تثبيت سياسة Version Pinning · توثيق Upgrade Policy · توثيق Compatibility Matrix"** (حرفياً §5) — **"لا يتم اعتماد أرقام الإصدارات قبل مراجعة التوافق الفعلي"** (حرفياً).

## النطاق

**المطلوب الثماني حرفياً §5:** تحديد إصدارات Node.js المدعومة (خط LTS — `>=20.11.0`) · إصدار Python المدعوم (`>=3.12`) · إصدار PostgreSQL المستهدف (16 — `postgres:16-alpine`) · توافق Next.js/React/TypeScript (^15.1/^19/^5.7) · توافق Django/DRF (5.2 LTS / 3.15+) · تثبيت Version Pinning · توثيق Upgrade Policy · توثيق Compatibility Matrix.

## التفاصيل التقنية

**آليات التثبيت الفعلية (فحص فعلي):** `packageManager: pnpm@9.15.9` (corepack — "pnpm Explicitly pinned" حرفياً §5) · `engines.node >=20.11.0` · pnpm-lock.yaml (2946 سطراً — `--frozen-lockfile` بCI حرفياً) · قيود pyproject (أرضية-سقف لكل اعتمادية) · أوسام compose مثبتة (`postgres:16-alpine`) · إصدارات الخطافات مثبتة (ruff v0.8.4 · prettier v3.1.0 · pre-commit-hooks v5.0.0) — **Upgrade Policy**: الترقية المقترحة تمر بالمسار المعتمد (مصفوفة توافق → مراجعة → اعتماد → lockfile جديد → CI أخضر) ولا تتم بحرية — **الحرفية الحاكمة**: "لا اعتماد أرقام قبل مراجعة التوافق الفعلي" — الإصدارات أعلاه **الحالة القائمة** المعروضة للاعتماد لا أرقاماً جديدة تفرض (D-43).

## الاعتماديات

[DEV-003](toolchain-compatibility-matrix.md) — التدقيق الفعلي · [ci.yml](../../../.github/workflows/ci.yml) — التثبيت التشغيلي · [ADR-1103](../../decisions/ADR-1103-runtime-version-management.md) · D-43.

## معايير القبول

- AC-04: إدارة الإصدارات موثقة (الثماني + آليات التثبيت الفعلية + مسار الترقية).
- الحالة: Proposed — Pending Approval (بوابة §26).

## المراجع

MVB-PH11 §5 · packageManager · pyproject · D-43.
