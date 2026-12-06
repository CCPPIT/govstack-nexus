# هندسة التشفير — Encryption Architecture

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | هندسة التشفير (D-111711 — §11.1 و§11.2) |
| **معرف الوثيقة** | MVB-PH11.1.17-D-111711 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.17 — ضمن 11.1 |

## الغرض

توثيق التشفير أثناء التخزين والنقل (§11.1-§11.2) — بجرد فعلي.

## النطاق

المخزن الخماسي · المنقول الستة · الجسد الحي.

## التفاصيل التقنية

### 1) التشفير أثناء التخزين (§11.1 — الخماسي)

Database Storage · Object Storage · Backups · Sensitive Files · Infrastructure Volumes — **والجسد**: volumes الحية بcompose (dev — بلا تشفير حجم — سلف CON المجمدة — الإنتاج بقرارات §9.4 و§11.1 سلف 11.1.16 — لا flip) — والنسخ مشفرة بالمتطلب السلفي (Encryption بمتطلبات Backup — D-111614).

### 2) التشفير أثناء النقل (§11.2 — الستة) والحرفية

Browser and Application · Application and API · Backend and Database · Backend and External Providers · Services and Workers · CI/CD and Deployment Targets — **"استخدام TLS بإعدادات آمنة، وتقييم mTLS للاتصالات الداخلية الحساسة"** — **والجسد الحي**: شبكة compose المحلية (dev — بلا TLS فعلي — §27: "إصدار TLS Certificates" خارج النطاق — سلف 11.1.16) — وTLS Termination بنمط Edge السلفي (§8 — D-111604 — تقييمياً) — وHTTPS بقاعدة المسارات السلفية (§7.5 — D-111603 — User→Frontend وFrontend→Backend HTTPS).

### 3) الاتساق السلفي

Encryption at Rest وin Transit بمبادئ الأمن السلفية (§16.2 — D-111612 — لا flip) وSecrets Rotation بالأسرار (D-111709) — والمعايير بالقرار ADR-111712 (Encryption Standards — PROPOSED).

## الاعتماديات

[key-management-specification.md](key-management-specification.md) — D-111710 · [network-security-specification.md](network-security-specification.md) — D-111713 · قرار ADR-111712.

## معايير القبول

AC-13 (توثيق Encryption Architecture) — الخماسي والسداسي بالحرفية والجسد.

## المراجع

- [../../infrastructure/docker/docker-compose.yml](../../infrastructure/docker/docker-compose.yml) — الحي · [security-standards.md](security-standards.md) — السلف · قرار ADR-111712.
