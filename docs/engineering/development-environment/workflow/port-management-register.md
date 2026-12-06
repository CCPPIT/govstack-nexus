# سجل إدارة المنافذ — Port Management Register

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | سجل المنافذ (LDW-012 — الخرج LDW-D12 · §17) |
| **معرف الوثيقة** | MVB-PH11.1.8-LDW-012 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.8 — ضمن 11.1 |

## الغرض

توثيق استراتيجية إدارة المنافذ (§17) — بالحرفية: **"هذه منافذ افتراضية توضيحية وليست منافذ معتمدة"** — بمحاذاة السلاسل السابقة (لا تعارض).

## النطاق

السجل الثماني · الاستراتيجية الخماسية · الجسد.

## التفاصيل التقنية

### 1) سجل المنافذ (§17 — بالحالة والجسد)

| Service | Example Port | Status | الجسد |
|---|---|---|---|
| Next.js | 3000 | **Proposed** | معلن فعلاً (nexus-web — "3000:3000") |
| Django API | 8000 | **Proposed** | معلن فعلاً (nexus-backend — "8000:8000") |
| PostgreSQL | 5432 | **Proposed** | معلن فعلاً (nexus-postgres — "5432:5432") |
| Redis | 6379 | **Optional** | معلن فعلاً (nexus-redis — Conditional) |
| Mailpit UI | 8025 | **Optional** | غائب — لا خدمة (فحص آلي) |
| Mailpit SMTP | 1025 | **Optional** | غائب |
| MinIO API | 9000 | **Optional** | غائب |
| MinIO Console | 9001 | **Optional** | غائب |

**"هذه منافذ افتراضية توضيحية وليست منافذ معتمدة"** — والاعتماد الرسمي للمنافذ الأربعة المعلنة يتبع قرار ADR-11194 (متسق مع حرفية 11.1.6: "لا يتم اعتماد أرقام منافذ أو فتح منافذ خارجية قبل مراجعة البيئة الفعلية").

### 2) استراتيجية إدارة المنافذ (§17 — الخماسية الحرفية)

**Port Conflict Detection** (فحص التعارض قبل التشغيل — تشخيص LDW-008 Network) · **Configurable Ports** (عبر الإعدادات لا الثابتة) · **Host/Container Port Separation** (فصل النشر عن الداخلي — CON-006) · **Minimal Port Exposure** (النشر الضروري فقط + تقييد SEC-CON-008 والربط المحلي الحصري) · **Documentation** (هذا السجل).

### 3) الاستراتيجية المستهدفة

السجل مصدر التوثيق الوحيد — وكل منفذ جديد خدمة معتمدة بقرار — وMailpit/MinIO تضيفان منافذها بقرارات اعتمادهما (ADR-1422/1423) — والتعارض تحدده أداة الفحص المستقبلية (dev:doctor) — بلا منافذ جديدة الآن (§24).

## الاعتماديات

[../local-services/networking-specification.md](../local-services/networking-specification.md) — LS-010 · [../containers/network-design.md](../containers/network-design.md) — CON-006 · قرار ADR-11194.

## معايير القبول

AC-14 (توثيق Port Management) — الثماني والخماسية والحرفية.

## المراجع

- [../database/windows-workflow.md](../database/windows-workflow.md) — DBE-017 (تشخيص التعارض) · [../../../architecture/repository/repository-decisions.md](../../../architecture/repository/repository-decisions.md) — ADR-1426.
