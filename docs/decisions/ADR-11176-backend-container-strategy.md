# ADR-11176: استراتيجية حاوية الخلفية (Backend Container Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11176 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) — **حالة §19 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.7 — ضمن 11.1 |

## السياق (Context)

§5.2 المتطلبات العشرة ومرحلتا البناء — والجسد المعلن المجمد: `infrastructure/docker/backend.Dockerfile` (python:3.12-slim · pip من pyproject · **مرحلة واحدة** · **بلا USER** · **CMD `runserver` حرفياً** — "الإنتاج: gunicorn/uvicorn" بالتعليق · بلا HEALTHCHECK بالصورة) — و§23: تعديل ملفات المشروع محظور.

## بيان المشكلة (Problem)

أي استراتيجية صورة خلفية تُعتمد وكيف تُغلق الفجوات الأربع؟

## محددات القرار (Decision Drivers)

المتطلبات العشرة · الفجوات (multi-stage · non-root · runserver بالإنتاج · healthcheck) · التعليق الحرفي (gunicorn/uvicorn) · /api/health/ القائم · §23.

## البدائل (Options)

1. **إعادة كتابة backend.Dockerfile الآن** — مرفوض: §23 — بقرار معتمد.
2. **اعتماد الصورة القائمة للإنتاج** — مرفوض: المتطلب 8 صريح (لا Development Server بالProduction) — runserver حرفياً.
3. **تثبيت gunicorn في pyproject الآن** — مرفوض: §23 (تعديل ملفات) + بلا بيئة نشر — بقرار التنفيذ.

## القرار المقترح (Proposed Decision)

استراتيجية **المرحلتين المستهدفتين**: Builder (System + Python Packages) → Runtime (minimal · **non-root** · gunicorn المرشح وفق التعليق الحرفي · HEALTHCHECK يستهدف /api/health/) — ومigrations منفصلة (`migrate --noinput` بأمر compose — الجسد القائم نمطاً مع DBE-011) — وتقييم lockfile pip (أداة القفل بقرار) — والتنفيذ بإعادة كتابة معتمدة بعد البوابة — التفصيل: [CON-005](../engineering/development-environment/containers/backend-dockerfile-specification.md).

## العواقب (Consequences)

إيجابية: مسار إنتاج صحيح موثق (فصل dev/prod حرفياً). سلبية: الصورة الحية dev-oriented مؤقتاً — موثقة.

## المخاطر (Risks)

Runtime Incompatibility (High) — python:3.12-slim متسق مع ci وBE-002.

## الأثر الأمني (Security Impact)

Non-Root + بلا credentials بالصورة (SEC-CON-001/005) — gunicorn لا debug.

## الأثر التشغيلي (Operational Impact)

الخادم الحي (runserver بالحاوية المعلنة) بلا تغيير حتى القرار.

## الأثر على الاختبار (Testing Impact)

22 اختباراً بلا حاوية — /api/health/ مغطى بtest_observability.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §24). — التفصيل: [CON-005](../engineering/development-environment/containers/backend-dockerfile-specification.md).
