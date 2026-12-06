# ADR-111507: استراتيجية صور الحاويات (Container Image Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111507 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) — **حالة §24 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.15 — ضمن 11.1 |

## السياق (Context)

§8.1 المرشحة الأربعة والحرفية: **"هذه الصور ليست موجودة حالياً، ويجب عدم إنشاء Dockerfiles قبل اعتماد تفاصيل Containerization"** — **والجسد الفعلي الدقيق**: الصور غير مبنية — و**ملفا Dockerfile موجودان بالجرد المجمد** (web.Dockerfile node:20-alpine · backend.Dockerfile python:3.12-slim — سلف CON المعتمد-باللصق) وcompose ×1 بخمس خدمات (postgres/redis/backend/celery-worker/web) — و§8.2 العشرة و§8.3 التسمية و"عدم الاعتماد على latest".

## بيان المشكلة (Problem)

أي استراتيجية صور تُعتمد فوق الملفين المجمدين؟

## محددات القرار (Decision Drivers)

الحرفية (لا Dockerfiles جديدة قبل الاعتماد) · العشرة (Minimal وNon-Root والفحص) · التسمية والDigest · الجسد (الملفان القائمان) · §28.

## البدائل (Options)

1. **Dockerfiles جديدة** — مرفوض: §28 (الإنشاء محظور) — والملفان القائمان مجمدان بلا تعديل.
2. **بناء الصور فوراً** — مرفوض: §28 (إنشاء Container Images محظور) — والصور غير مبنية فعلاً.
3. **latest بالإنتاج** — مرفوض: §8.3 حرفياً — Digest مرجع الإنتاج.

## القرار المقترح (Proposed Decision)

استراتيجية **الصور-على-الملفين-المجمدين**: Web Image وAPI Image من Dockerfiles ×2 القائمة (بلا تعديل — سلف CON) — وWorker Image وMigration Job Image بقرارين مستقبليين عند اعتمادهما (§8.1) — والعشرة متطلبات القبول (المتحققة فعلاً: Minimal · Explicit Dependencies · Health Checks — والبقية بقرارات الأمان) — والتسمية والDigest وعدم latest قيود الإنتاج — والبناء فعلياً بقرار (Stage 2 — §30) — التفصيل: [D-111504](../engineering/development-environment/cicd/container-image-strategy.md).

## العواقب (Consequences)

إيجابية: لا هدم — الملفان المجمدان أساساً معتمداً. سلبية: بلا صور مبنية — Stage 2 بقرارها.

## المخاطر (Risks)

Unverified Images (§27) — "Image Scanning and Verification" تعالج حرفياً.

## الأثر الأمني (Security Impact)

Non-Root وNo Embedded Secrets والفحص — قيود الإنتاج.

## الأثر التشغيلي (Operational Impact)

compose الحي كما هو (dev — بلا tags إنتاجية).

## الأثر على الاختبار (Testing Impact)

Health Checks الحية نمط التحقق بعد النشر (D-111515).

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §29). — التفصيل: [D-111504](../engineering/development-environment/cicd/container-image-strategy.md).
