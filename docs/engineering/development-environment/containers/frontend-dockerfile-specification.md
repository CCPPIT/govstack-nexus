# مواصفة Dockerfile الواجهة — Frontend Dockerfile Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة Dockerfile الواجهة (CON-004 — الخرج CON-D04 · §5.1) |
| **معرف الوثيقة** | MVB-PH11.1.7-CON-004 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.7 — ضمن 11.1 |

## الغرض

توثيق استراتيجية صورة الواجهة (§5.1) — المتطلبات التسعة ومراحل البناء الثلاث — بجرد فعلي للـDockerfile المعلن المجمد وثقب فجواته (بلا تعديل — §23).

## النطاق

المتطلبات التسعة · المراحل · الفجوات الموثقة · قرار standalone.

## التفاصيل التقنية

### 1) المتطلبات المعمارية التسعة (§5.1 حرفياً) — مقابل الجسد

| # | المتطلب | الجسد القائم (web.Dockerfile) |
|---|---|---|
| 1 | استخدام Multi-Stage Build | **فجوة** — مرحلة واحدة |
| 2 | فصل Dependencies عن Production Runtime | **فجوة** — تثبيت شامل |
| 3 | استخدام Lockfile موثوق | **فجوة صريحة** — `pnpm install --no-frozen-lockfile` (تعليق حرفي) يخالف القفل pnpm-lock.yaml (2946 سطراً) |
| 4 | تفعيل Production Build | **فجوة** — CMD dev حرفياً ("الإنتاج: next build && next start" بالتعليق) |
| 5 | تقليل حجم Image | جزئي — node:20-alpine خفيف · بلا multi-stage تنظيف |
| 6 | تشغيل التطبيق بمستخدم غير Root | **فجوة** — بلا USER |
| 7 | عدم تضمين Secrets داخل Image | **منفذ** — .dockerignore يمنع **/.env (ROOT-006) |
| 8 | دعم Development Mode بصورة منفصلة | **فجوة** — صورة تطوير وحيدة |
| 9 | توافق Next.js Runtime مع إعدادات المشروع الفعلية | منفذ جزئياً — node:20 متسق مع pnpm/corepack القائم |

### 2) مراحل البناء المقترحة (§5.1)

**Stage 1: Dependencies** (Install Dependencies) → **Stage 2: Builder** (Build Next.js Application) → **Stage 3: Runner** (Minimal Runtime · Non-Root User · Application Startup) — والتنفيذ بإعادة كتابة `infrastructure/docker/web.Dockerfile` **بقرار معتمد** بعد البوابة (§23: تعديل ملفات المشروع محظور الآن).

### 3) قرار standalone output (§5.1 الحرفية)

**"يجب تقييم Next.js standalone output ومدى ملاءمته للمشروع قبل اعتماده"** — التقييم: standalone يقلص الـRunner ويستبعد pnpm جزئياً، لكنه يغيّر سير التطوير الحالي (`pnpm --filter @nexus/web dev`) ويتطلب مراجعة next.config القائم — القرار: تقييم موثق بقرار ADR-11175 (Proposed) — **بلا اعتماد مسبق**.

### 4) الاستراتيجية المستهدفة

صورتان: تطوير (dev mode · bind mounts · corepack pnpm) وإنتاج (multi-stage · standalone عند اعتماده · non-root · `next start`) — وتسمية مقترحة `govstack-nexus-web` (CON-013) — والتجميد الحالي كامل (§23).

## الاعتماديات

[backend-dockerfile-specification.md](backend-dockerfile-specification.md) — CON-005 · [image-build-strategy.md](image-build-strategy.md) — CON-013 · قرار ADR-11175.

## معايير القبول

AC-04 (تحديد استراتيجية Frontend Image) — التسعة بالجسد والفجوات والمراحل الثلاث.

## المراجع

- [../frontend/nextjs-environment-specification.md](../frontend/nextjs-environment-specification.md) — FE-004 · [.dockerignore](../../../../.dockerignore) — ROOT-006.
