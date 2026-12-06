# استراتيجية صور الحاويات — Container Image Strategy

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | صور الحاويات (D-111504 — §8) |
| **معرف الوثيقة** | MVB-PH11.1.15-D-111504 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.15 — ضمن 11.1 |

## الغرض

توثيق هندسة صور الحاويات (§8) — **"يمكن تقييم استخدام Docker Container Images لتوحيد بيئات التشغيل"** — بجرد فعلي دقيق.

## النطاق

المرشحة الأربع · المتطلبات العشرة · التسمية وDigest.

## التفاصيل التقنية

### 1) المكونات المرشحة (§8.1 — الأربعة) والجسد الدقيق

Web Image (Frontend) · API Image (Django Backend) · Worker Image (Background Jobs عند اعتمادها) · Migration Job Image (تنفيذ Migrations ضمن عملية مضبوطة) — **والحرفية الحاكمة: "هذه الصور ليست موجودة حالياً، ويجب عدم إنشاء Dockerfiles قبل اعتماد تفاصيل Containerization"** — **والجسد الفعلي الدقيق (الفحص الآلي)**: الصور **غير مبنية** فعلاً (صفر Images منشأة) — و**ملفا Dockerfile موجودان بالجرد المجمد** (infrastructure/docker: web.Dockerfile — node:20-alpine + corepack/pnpm · backend.Dockerfile — python:3.12-slim — سلف الحاويات المعتمد-باللصق، بلا تعديل — §28: إنشاء Dockerfiles محظور والتوسع بقرار) — وWorker وMigration Image غير موجودين أصلاً (بقراري مستقبلهما).

### 2) متطلبات الصور (§8.2 — العشرة)

Multi-Stage Builds Where Appropriate · Minimal Base Images (**متحققة فعلاً**: alpine/slim) · Non-Root Execution · Explicit Runtime Dependencies (**متحققة فعلاً**: pip من pyproject أولاً) · Health Check Strategy (**موجودة فعلاً بcompose** — نمط سلف CON) · Image Vulnerability Scanning · Image Digest Tracking · Image Signing Assessment · **"No Embedded Secrets"** · Controlled Base Image Updates — والبقية بقرارات الأمان (D-111513).

### 3) استراتيجية التسمية (§8.3)

نمط `govstack-nexus-<component>:<release-version>` (web · api · worker) — **"ويجب دعم التتبع بواسطة Image Digest، وعدم الاعتماد على latest كمرجع وحيد لنسخة إنتاج"** — والجسد: الصور بالcompose تبنى محلياً بلا tags إنتاجية (نمط dev الحي — §28).

## الاعتماديات

[../containers/](../containers/) — سلف الحاويات (Dockerfiles المجمدة) · [artifact-management.md](artifact-management.md) — D-111503 · قرار ADR-111507.

## معايير القبول

AC-07 (تحديد Containerization Strategy) — الأربعة والعشرة والتسمية بالجرد الدقيق.

## المراجع

- [../../../../../infrastructure/docker/docker-compose.yml](../../../../infrastructure/docker/docker-compose.yml) — الحي المجمد · [registry-evaluation.md](registry-evaluation.md) — D-111505 · قرار ADR-111507.
