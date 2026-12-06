# مواصفات إدارة الإصدارات — Release Management Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | إدارة الإصدارات (D-111510 — §14) |
| **معرف الوثيقة** | MVB-PH11.1.15-D-111510 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.15 — ضمن 11.1 |

## الغرض

توثيق هندسة الإصدارات (§14) — دورة الحياة والبيانات الوصفية والترقيم والملاحظات — بجرد فعلي.

## النطاق

الدورة التسعية · البيانات الاثنا عشرية · الترقيم · الملاحظات الثمانية.

## التفاصيل التقنية

### 1) دورة حياة الإصدار (§14.1 — التسعة)

Development → Code Freeze / Release Scope → Release Candidate → Automated Validation → Staging Verification → Release Approval → Production Release → Post-Release Verification → Release Closure — والجسد: صفر إصدار فعلي (version 0.1.0 المنتج الوحيد — §28).

### 2) بيانات الإصدار الوصفية (§14.2 — الاثنا عشر)

Release ID · Release Version · Release Date · Source Commit · Included Changes · Artifact References · Dependency Changes · Database Migration References · Security Validation Results · Test Results · Approval Record · Deployment History — **والتتبع الحاكم (CD-009) يتحقق بالحقول (Source Commit · Artifact References · Deployment History)** — متسق مع هوية الـArtifact (D-111503) وحقول النتائج (D-111410).

### 3) استراتيجية الترقيم (§14.3) والحرفية الحاكمة

Semantic Versioning (MAJOR.MINOR.PATCH — MAJOR غير متوافقة · MINOR ميزات متوافقة · PATCH إصلاحات متوافقة) — **"يجب تحديد سياسة إصدار مستقلة للمكونات إذا كانت Frontend وBackend تتطلبان دورة إصدار مختلفة"** — **والجسد الحي المنفذ فعلاً**: "ملاحظة الإصدارات (§16)" بCHANGELOG ("الإصدار 0.1.0 في هذا الملف هو إصدار المنتج؛ إصدارات الحزم الداخلية (@nexus/* وgovstack-nexus-backend) تُدار داخل كل حزمة وقد تتقدم عنها — يُوثق الفرق عند أول إصدار رسمي") — السياسة السلفية نمطاً معتمداً.

### 4) ملاحظات الإصدار (§14.4 — الثمانية)

New Features · Improvements · Bug Fixes · Breaking Changes · Security Fixes · Migration Notes · Known Issues · Deployment Notes — **نمط CHANGELOG الحي فعلاً** (أُضيف Added — Keep a Changelog — سلفاً).

## الاعتماديات

[../../../../../CHANGELOG.md](../../../../CHANGELOG.md) — نمط الإصدارات الحي · [deployment-approval-policy.md](deployment-approval-policy.md) — D-111511 · قرار ADR-111512.

## معايير القبول

AC-13 (تحديد Release Versioning Strategy) — SemVer والاستقلالية بالجسد الحي.

## المراجع

- [artifact-management.md](artifact-management.md) — D-111503 · [release-observability.md](release-observability.md) — D-111516 · قرار ADR-111512.
