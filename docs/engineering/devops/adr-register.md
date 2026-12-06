# سجل قرارات المرحلة 11 (ADR Register)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | سجل قرارات المرحلة — بيئة التطوير وDevOps |
| **معرف الوثيقة** | MVB-PH11-DEV-019 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11 |

## الغرض

خريطة قرارات المرحلة العشرين (§21) — كل قرار بأقسامه الحرفية (Context · Problem · Proposed Decision · Alternatives · Consequences + امتدادات السلسلة بالآثار الثلاثة) — **"كل قرار يبقى PROPOSED إلى حين المراجعة والاعتماد"** (حرفياً §21) — كلها بحالة **Proposed — Pending Approval (بوابة §26)**.

## النطاق

| القرار | الوثيقة التفصيلية | الحالة |
|---|---|---|
| [ADR-1101](../../decisions/ADR-1101-development-environment-strategy.md) | استراتيجية بيئة التطوير | Proposed — بوابة §26 |
| [ADR-1102](../../decisions/ADR-1102-operating-system-support.md) | دعم أنظمة التشغيل | Proposed — بوابة §26 |
| [ADR-1103](../../decisions/ADR-1103-runtime-version-management.md) | إدارة إصدارات بيئة التشغيل | Proposed — بوابة §26 |
| [ADR-1104](../../decisions/ADR-1104-frontend-toolchain.md) | سلسلة أدوات الواجهة الأمامية | Proposed — بوابة §26 |
| [ADR-1105](../../decisions/ADR-1105-python-dependency-manager.md) | مدير اعتماديات Python | Proposed — بوابة §26 |
| [ADR-1106](../../decisions/ADR-1106-environment-configuration.md) | تهيئة البيئات | Proposed — بوابة §26 |
| [ADR-1107](../../decisions/ADR-1107-local-database-strategy.md) | استراتيجية قاعدة البيانات المحلية | Proposed — بوابة §26 |
| [ADR-1108](../../decisions/ADR-1108-docker-development-strategy.md) | استراتيجية Docker للتطوير | Proposed — بوابة §26 |
| [ADR-1109](../../decisions/ADR-1109-container-orchestration-scope.md) | نطاق تنظيم الحاويات | Proposed — بوابة §26 |
| [ADR-1110](../../decisions/ADR-1110-code-quality-toolchain.md) | سلسلة أدوات جودة الكود | Proposed — بوابة §26 |
| [ADR-1111](../../decisions/ADR-1111-testing-environment.md) | بيئة الاختبار | Proposed — بوابة §26 |
| [ADR-1112](../../decisions/ADR-1112-git-hooks-strategy.md) | استراتيجية خطافات Git | Proposed — بوابة §26 |
| [ADR-1113](../../decisions/ADR-1113-ci-platform-selection.md) | اختيار منصة CI | Proposed — بوابة §26 |
| [ADR-1114](../../decisions/ADR-1114-ci-pipeline-architecture.md) | معمارية خط CI | Proposed — بوابة §26 |
| [ADR-1115](../../decisions/ADR-1115-cd-governance.md) | حوكمة CD | Proposed — بوابة §26 |
| [ADR-1116](../../decisions/ADR-1116-secrets-management.md) | إدارة الأسرار | Proposed — بوابة §26 |
| [ADR-1117](../../decisions/ADR-1117-observability-foundation.md) | أساس المراقبة | Proposed — بوابة §26 |
| [ADR-1118](../../decisions/ADR-1118-build-artifact-strategy.md) | استراتيجية البناء والمخرجات | Proposed — بوابة §26 |
| [ADR-1119](../../decisions/ADR-1119-infrastructure-as-code.md) | البنية-ك-كود | Proposed — بوابة §26 |
| [ADR-1120](../../decisions/ADR-1120-developer-documentation.md) | توثيق المطور | Proposed — بوابة §26 |

## التفاصيل التقنية

**التسويات المركزية:** C-30 (استراتيجية البيئة والأساس القائم من 10.2 — الجرد الفعلي) وD-43 (تأجيل التنفيذ التأسيسي — §25 حرفياً: المحظور الأحد عشر + "لا اعتماد أداة قبل Compatibility Audit" + PASS بعد التحقق الفعلي حصراً) — في [سجل القرارات](../../architecture/repository/repository-decisions.md).

**قائمة المرسيات:** الأساس القائم (packageManager · pnpm-lock · ci.yml · pre-commit · compose+Dockerfiles · .env.example · setup-dev/ps1 ×3) · ISA-012/015/017 · BIR-001..020 · PV-002 · REP-009 · D-06 (develop) · D-09 (prettier استثناء md) · C-29/D-30..D-43.

## الاعتماديات

كل وثائق DEV-DEL-001..018/020 · [سجل القرارات](../../architecture/repository/repository-decisions.md) · C-30/D-43.

## معايير القبول

- AC-19: جميع القرارات المعمارية موثقة (20/20 بالجدول أعلاه).
- الحالة: Proposed — Pending Approval (بوابة §26).

## المراجع

MVB-PH11 §21 · §22 (DEV-DEL-001..020) · C-30/D-43.
