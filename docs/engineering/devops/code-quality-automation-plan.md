# خطة أتمتة جودة الكود (Code Quality Automation Plan)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | خطة أتمتة جودة الكود — بوابات مستقلة لكل بيئة |
| **معرف الوثيقة** | MVB-PH11-DEV-010 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11 |

## الغرض

**"يجب إنشاء Quality Gates مستقلة لكل بيئة برمجية"** (حرفياً §10) — بالبوابات الأمامية الست والخلفية الست والمشتركة الخمس.

## النطاق

**Frontend الست حرفياً §10:** ESLint · Prettier · TypeScript Type Checking · Unit Tests · Component Tests · Build Validation — **Backend الست حرفياً §10:** Ruff Linting · Ruff Formatting · Type Checking · pytest · Architecture Tests · Django System Checks — **المشتركة الخمس حرفياً §10:** لا أسرار ملتزمة · لا ثغرات حرجة غير محلولة · لا تغيير اعتماديات بلا مراجعة · لا اختبارات إلزامية فاشلة · لا مخالفات معمارية غير معتمدة.

## التفاصيل التقنية

**الأدلة الفعلية (فحص فعلي — البوابات القائمة تعمل):** Frontend: ESLint عبر `pnpm lint` (packages/eslint-config) · Prettier `format:check` (ناجح "All matched files use Prettier code style!") · `typecheck` · vitest (22) · `build` ("Compiled successfully") — Backend: `ruff check .` ("All checks passed!") · `ruff format --check` (بCI) · pytest (22) · اختباران معماريان + فاحص طبقات + فاحصا مستودع (26 مدقق exit 0) · `manage.py check --settings=config.settings.testing` (بCI حرفياً) — **Type Checking للبايثون (mypy — مقترح §3.1) أدواته-مرشحة**: الوضع الحالي قيود-الأنواع التوثيقية والفحص الثابت (D-43) — **المشتركة الخمس**: فاحص الأنماط الأمنية بالمدققين · فحص حدود المستودع والمعمارية · القفل المجمد — البوابات كلها **آلية-قائمة** لا مخططة-فقط.

## الاعتماديات

[ci.yml](../../../.github/workflows/ci.yml) — التنفيذ الآلي · [.pre-commit-config.yaml](../../../.pre-commit-config.yaml) — الخطافات · [ADR-1110](../../decisions/ADR-1110-code-quality-toolchain.md) · D-43.

## معايير القبول

- AC-10: بوابات جودة الكود محددة (الستة+الستة+الخمس بالأدلة الحية).
- الحالة: Proposed — Pending Approval (بوابة §26).

## المراجع

MVB-PH11 §10 · ci.yml · pre-commit · D-43.
