# مواصفات اختبار أمن البنية التحتية — Infrastructure Security Test Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | أمن البنية (D-111815 — §19) |
| **معرف الوثيقة** | MVB-PH11.1.18-D-111815 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.18 — ضمن 11.1 |

## الغرض

توثيق التحقق من إعدادات البنية "لا تحتوي على إعدادات مكشوفة أو غير آمنة" (§19) — بجرد فعلي.

## النطاق

النطاق الحادي عشري · المرشحون الستة · الحرفية.

## التفاصيل التقنية

### 1) نطاق الفحص (§19 — الحادي عشري)

Network Exposure · Firewall Rules · Public Storage · Database Exposure · TLS Configuration · Administrative Access · IAM Permissions · Backup Security · Cloud Configuration · Infrastructure Drift · Logging Configuration — **والجسد الحي**: النطاق التصوري مقابلاً بالجرد الفعلي المجمد (لا Cloud ولا Firewall ولا IAM فعلياً — §27 سلفاً — وcompose الحي بports localhost وPostgreSQL غير معرّضة — سلاسل السلف — لا flip) — وDrift Detection والLogging Configuration بسلاسل CFG-013 وLDW-008 — لا flip.

### 2) المرشحون (§19 — الستة) والحرفية

Checkov · Trivy · Prowler · ScoutSuite · OpenSCAP (**"بحسب البيئة"**) · Cloud-native Security Assessment Tools — **"لا يتم اعتماد أي أداة أو تشغيلها على بيئة فعلية قبل تحديد النطاق"** — متسقة حرفياً مع §36 ("تشغيل أدوات فحص على مستودع غير محدد أو غير مصرح به" و"تغيير إعدادات Firewall أو Cloud" خارج النطاق) وCSPM السلفي ("اختيار الأداة يعتمد على مزود السحابة والبنية المعتمدة" — D-111714 — لا flip) — والجسد: صفر أدوات مثبتة (فحص آلي).

## الاعتماديات

[../security/infrastructure-security-architecture.md](../security/infrastructure-security-architecture.md) — D-111612 سلفاً · [iac-security-test-specification.md](iac-security-test-specification.md) — D-111817 · قرار ADR-111813.

## معايير القبول

AC-16 (توثيق Infrastructure Security Tests) — الحادي عشري والستة بالحرفية.

## المراجع

- [../../infrastructure/](../../infrastructure/) — الحي ×7 · [container-security-test-specification.md](container-security-test-specification.md) — D-111816 · قرار ADR-111813.
