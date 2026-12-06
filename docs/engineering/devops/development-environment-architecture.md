# معمارية بيئة التطوير (Development Environment Architecture)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | معمارية بيئة التطوير |
| **معرف الوثيقة** | MVB-PH11-DEV-001 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11 |

## الغرض

تأسيس بيئة تطوير موحدة قابلة-للإعادة — الهدف الحرفي §1: **"أن يتمكن أي Developer من استنساخ المشروع وتجهيز بيئته وتشغيل مكوناته وتنفيذ الاختبارات والتحقق من جودة الكود بطريقة موحدة وموثقة"** — بمعمارية §3.1/§3.2.

## النطاق

**المكدس المقترح حرفياً §3.1 (17 مكوناً):** Windows 11 / Linux · Visual Studio Code · Node.js · pnpm · Turborepo · Next.js · TypeScript · Python · Django · Django REST Framework · **uv أو Poetry — قرار معلق** · PostgreSQL · Docker · Docker Compose للتطوير المحلي إن برر · Git · **GitHub Actions — مرشح** · Vitest/Playwright · pytest/pytest-django · Ruff/ESLint/Prettier · OpenAPI — **ملاحظة §3.1 الحرفية: "هذه تقنيات مقترحة وليست قائمة معتمدة نهائياً — يجب إجراء Compatibility Audit قبل تثبيت الإصدارات أو إنشاء ملفات التشغيل"**.

## التفاصيل التقنية

**معمارية التطوير حرفياً §3.2:** Developer Workstation → VS Code → Git Repository → Development Toolchain → (Frontend Workspace: Next.js/TypeScript · Backend Workspace: Django/Python) → API Contracts OpenAPI → PostgreSQL → Local Testing → Quality Gates → Continuous Integration → Build & Validation — **الأدلة الفعلية (فحص فعلي)**: المكدس المقترح **موجود فعلاً** بجذر المستودع (monorepo pnpm+turbo · apps/web · apps/backend · packages/api-contracts) وفق [المصفوفة](toolchain-compatibility-matrix.md) — المفقود الوحيد من المكدس: مدير Python الموحد (D-43) واعتماد منصة CI (D-43).

## الاعتماديات

[DEV-003](toolchain-compatibility-matrix.md) — التدقيق · [DEV-004](runtime-version-policy.md) — الإصدارات · [ADR-1101](../../decisions/ADR-1101-development-environment-strategy.md) · C-30 · D-43.

## معايير القبول

- AC-01: معمارية بيئة التطوير معتمدة (معروضة على بوابة §26).
- الحالة: Proposed — Pending Approval (بوابة §26).

## المراجع

MVB-PH11 §1 · §3 · C-30 · D-43.
