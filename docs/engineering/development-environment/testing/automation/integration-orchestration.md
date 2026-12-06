# خطة تنسيق اختبارات التكامل — Integration Test Orchestration Plan

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | تنسيق التكامل (D-111406 — §8) |
| **معرف الوثيقة** | MVB-PH11.1.14-D-111406 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.14 — ضمن 11.1 |

## الغرض

توثيق اختبار التفاعل بين مكونات النظام (§8) — **"دون الاعتماد على بيئة إنتاج أو خدمات خارجية حقيقية"** — بجرد فعلي.

## النطاق

الاعتماديات السبع · البروفايلات الخمسة · قاعدة الاقتصاد.

## التفاصيل التقنية

### 1) اعتماديات التكامل (§8.2 — السبعة)

Django Backend (تشغيل واختبار) · PostgreSQL (Persistence) · Redis (Cache/Broker **عند اعتماده**) · Celery (Background Jobs **عند اعتماده**) · Object Storage (الملفات) · External APIs (Mock أو Sandbox) · Identity Provider (Authentication Integration) — والجسد: Redis وCelery **قائمة بالاعتماديات فعلاً** (celery[redis] + redis — pyproject الحي) والمحاكاة بقرارات 11.1.13 (D-111306..111313 — لا تعارض).

### 2) بروفايلات التكامل (§8.3 — A..E)

**Profile A — Minimal** (Frontend + Backend + Test DB) · **Profile B — Standard** (Minimal + Email Simulation + API Mocks) · **Profile C — Extended** (Standard + Redis + Celery + Object Storage Simulation) · **Profile D — Contract** (OpenAPI Validation + Contract Tests + Compatibility) · **Profile E — E2E** (Frontend + Backend + Database + Supporting Services + Browser Automation) — **متطابقة حرفياً مع بروفايلات 11.1.13 (Minimal/Standard/Extended/Contract/E2E — D-111314 سلفاً — اتساق AC)** — **وقاعدة الاقتصاد الحاكمة: "يجب تشغيل أقل عدد ممكن من الخدمات المطلوبة لكل نوع اختبار، لتقليل وقت التنفيذ واستهلاك الموارد"**.

### 3) الجسد الحي

البنية تشغَّل فعلاً بلا خدمات: Profile A يوفيه بلا Docker (:memory: + EAGER + vitest — نمط مثبت سلفاً) — وtests/integration README placeholder (بلا اختبارات — فحص آلي — §26: لا تنفيذ E2E ولا إنشاء قواعد) — والبروفايلات B..E تفعيلها بقرارات 11.1.13 المعتمدة عند حاجتها.

## الاعتماديات

[local-integration-environment.md](../integration/local-integration-environment.md) — D-111314 السلفي (البروفايلات المطابقة) · [backend-test-automation.md](backend-test-automation.md) — D-111404 · قرار ADR-111406.

## معايير القبول

AC-06 (تحديد Integration Testing) — السبعة والخمسة وقاعدة الاقتصاد.

## المراجع

- [../../../../../apps/backend/tests/integration/](../../../../../apps/backend/tests/integration/) — Placeholder الحي · [parallelization-strategy.md](parallelization-strategy.md) — D-111413 · قرار ADR-111406.
