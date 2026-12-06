# تصميم السجلات والتشخيص — Logging and Diagnostics Design

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | السجلات والتشخيص (LDW-008 — الخرج LDW-D08 · §12) |
| **معرف الوثيقة** | MVB-PH11.1.8-LDW-008 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.8 — ضمن 11.1 |

## الغرض

توثيق وحدة الوصول للسجلات (§12.1) وفئات التشخيص (§12.2) وبنية تقرير التشخيص (§12.3) — بالحرفية الحاكمة: **"يجب ألا يتضمن التقرير كلمات المرور أو Tokens أو أي بيانات سرية"**.

## النطاق

المصادر الستة · الفئات العشر · بنية التقرير.

## التفاصيل التقنية

### 1) مصادر السجلات (§12.1 — الستة)

Frontend Logs · Backend Logs · Database Logs · Worker Logs · Container Logs · Development Tool Logs — والوحدة: **"يجب توحيد الوصول إلى Logs عبر واجهة واضحة"** (dev:logs المقترحة — والجسد: docker logs + سجلات JSON→stdout بBE-013 وADR-11184).

### 2) فئات التشخيص (§12.2 — العشر بالأمثلة الحرفية)

Runtime (Python or Node Runtime Failure) · Dependency (Missing Package) · Database (Connection Refused) · Network (Port Conflict) · Configuration (Missing Environment Variable) · Container (Container Exited) · Application (Startup Exception) · Testing (Failed Test) — واتصال DBE-017 (التشخيص الخمسي القائم: Port Conflicts · Connection Refused · Authentication Failures...).

### 3) بنية تقرير التشخيص (§12.3 — الثماني حرفياً)

Environment · Runtime Versions · Configuration Validation · Service Status · Port Availability · Dependency Status · Recent Errors · **Suggested Resolution** — والحرفية الحاكمة: بلا كلمات مرور أو Tokens أو أي بيانات سرية (حقل السجلات المحدود الأربعة — BE-013 — منفذ سلفاً) — والبنية مستقبل dev:doctor بقرار ADR-11192.

### 4) الاستراتيجية المستهدفة

dev:logs (تجميع المصادر) وdev:doctor (التقرير الثماني) توثيق مقترح بقرار — والقاعدة السلفية: "أدوات التشخيص المناسبة أولاً" (§16 سابقة) — والجسد القائم (docker logs · /api/health/ · test_observability) يتجمد (§24).

## الاعتماديات

[service-readiness-specification.md](service-readiness-specification.md) · [../database/windows-workflow.md](../database/windows-workflow.md) — DBE-017 · [../backend/logging-specification.md](../backend/logging-specification.md) — BE-013 · قرار ADR-11192.

## معايير القبول

AC-08 (تحديد Logging Strategy) — الستة · AC-09 (تحديد Diagnostics Workflow) — العشر والثماني والحرفية.

## المراجع

- [logging-diagnostics-design.md](logging-diagnostics-design.md) — تسلسل LDW · [../containers/containerization-architecture.md](../containers/containerization-architecture.md) — §13 السجلات.
