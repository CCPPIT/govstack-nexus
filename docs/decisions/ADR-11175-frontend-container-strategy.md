# ADR-11175: استراتيجية حاوية الواجهة (Frontend Container Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11175 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) — **حالة §19 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.7 — ضمن 11.1 |

## السياق (Context)

§5.1 المتطلبات التسعة ومراحل البناء الثلاث والحرفية: **"يجب تقييم Next.js standalone output ومدى ملاءمته للمشروع قبل اعتماده"** — والجسد المعلن المجمد: `infrastructure/docker/web.Dockerfile` (node:20-alpine · corepack pnpm · **مرحلة واحدة** · **`--no-frozen-lockfile` حرفياً** · **بلا USER** · CMD dev: `pnpm --filter @nexus/web dev`) — و§23: تعديل ملفات المشروع محظور.

## بيان المشكلة (Problem)

أي استراتيجية صورة واجهة تُعتمد وكيف تُغلق فجواتها الأربع الموثقة؟

## محددات القرار (Decision Drivers)

المتطلبات التسعة · الفجوات الموثقة (multi-stage · lockfile موثوق · non-root · فصل dev/prod) · الحرفية standalone · pnpm-lock القائم (2946 سطراً — Frozen) · §23.

## البدائل (Options)

1. **إعادة كتابة web.Dockerfile الآن (multi-stage + non-root)** — مرفوض: §23 (تعديل ملفات المشروع) — التنفيذ بقرار معتمد.
2. **اعتماد الصورة القائمة كما هي نهائياً** — مرفوض: تخالف المتطلبات 1-4/6/8 حرفياً.
3. **standalone output فوراً** — مرفوض: الحرفية تقييم-قبل-اعتماد — بمراجعة next.config وسير dev.

## القرار المقترح (Proposed Decision)

استراتيجية **المراحل الثلاث المستهدفة**: Stage 1 Dependencies (بـ`pnpm install --frozen-lockfile` — قفل موثوق يغلق فجوة --no-frozen-lockfile) → Stage 2 Builder (next build) → Stage 3 Runner (minimal · **non-root** · startup) — وصورة تطوير منفصلة (dev mode) — وstandalone يقيَّم بقرار (فرضية إيجابية للحجم — بلا اعتماد مسبق) — والتنفيذ بإعادة كتابة معتمدة بعد البوابة — التفصيل: [CON-004](../engineering/development-environment/containers/frontend-dockerfile-specification.md).

## العواقب (Consequences)

إيجابية: خطة إغلاق الفجوات الأربع موثقة بالمتطلبات. سلبية: الصورة الحية تبقى مخالفة مؤقتاً — موثقة بقرارها.

## المخاطر (Risks)

Dependency Conflicts (Medium — §22) — frozen-lockfile يعالج.

## الأثر الأمني (Security Impact)

Non-Root (SEC-CON-001) وSecret Protection (SEC-CON-005 — منفذ) معياران.

## الأثر التشغيلي (Operational Impact)

CMDs الحية تبقى — Hot Reload محفوظ بالتطوير.

## الأثر على الاختبار (Testing Impact)

الاختبار مستقل — turbo build/pnpm tests بلا حاويات.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §24). — التفصيل: [CON-004](../engineering/development-environment/containers/frontend-dockerfile-specification.md).
