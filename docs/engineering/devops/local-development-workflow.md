# سير عمل التطوير المحلي (Local Development Workflow)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | سير عمل التطوير المحلي — الأوامر الفعلية |
| **معرف الوثيقة** | MVB-PH11-DEV-007 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11 |

## الغرض

توثيق سير عمل المطور — **"يجب توثيق أوامر التشغيل الفعلية بعد اعتماد الأدوات وفحص بنية المستودع"** و**"لا نفترض أن جميع الأوامر أو الخدمات موجودة بالفعل"** (حرفياً §8) — والمفاجأة: **الأوامر موجودة فعلاً وموثقة ومفحوصة**.

## النطاق

**التدفق الحرفي §8:** Clone Repository → Read Documentation → Check Prerequisites → Install Dependencies → Configure Local Environment → Start Required Services → Run Frontend & Backend → Execute Tests → Run Quality Checks → Commit Changes.

## التفاصيل التقنية

**التنفيذ الفعلي لكل خطوة (فحص فعلي):** الاستنساخ (git) → [README](../../../README.md) (الرؤية والبنية والمتطلبات) → [setup-dev.ps1](../../../scripts/development/setup-dev.ps1) يفحص node/pnpm/python/git آلياً → `pnpm install --frozen-lockfile` + venv بايثون (السكربت نفسه) → إنشاء .env من .env.example (السكربت) → `docker compose -f infrastructure/docker/docker-compose.yml up -d postgres redis` (+ [dev-up.ps1](../../../scripts/development/dev-up.ps1)) → `python manage.py runserver` (بackend:8000) + `pnpm dev` (web:3000) → `pnpm test` (vitest 22) + `pytest` (22) → `pnpm lint · format:check · typecheck · build` + `ruff check` + مدققون 26 → pre-commit عند الالتزام — **سكربتات 10.2 الثلاثة**: setup-dev · dev-up · dev-commands — **لا أمر جديد يضاف ولا سكربت يعدل** (§25 — D-43) — ما ينشأ مستقبلاً يوثق هنا بعد اعتماده.

## الاعتماديات

[DEV-002](workstation-specification.md) — المتطلبات · [DEV-008](docker-architecture-specification.md) — الخدمات · [ADR-1106](../../decisions/ADR-1106-environment-configuration.md) · D-43.

## معايير القبول

- AC-07: سير العمل المحلي محدد (التدفق الحرفي بالأوامر الفعلية الموثقة).
- الحالة: Proposed — Pending Approval (بوابة §26).

## المراجع

MVB-PH11 §8 · README (البدء السريع) · scripts/development · D-43.
