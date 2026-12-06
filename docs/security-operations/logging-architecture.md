# معمارية السجلات المركزية — Centralized Logging Architecture

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | معمارية السجلات (D-111903 — §6) |
| **معرف الوثيقة** | MVB-PH11.1.19-D-111903 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.19 — ضمن 11.1 |

## الغرض

توثيق تجميع السجلات من مصادر متعددة في نظام مركزي — بجرد فعلي.

## النطاق

المصادر التسعة · الفئات العشرية · Schema المنظم · المتطلبات الحادية عشرية.

## التفاصيل التقنية

### 1) المصادر والفئات (§6.1 و§6.2 — التسعة والعشرة)

Frontend · Backend · API Gateway · Database · Identity Provider · Infrastructure · Containers · CI/CD · Cloud Provider · External Integrations — والفئات العشرية (Application · Access · Authentication · Authorization · Audit · Infrastructure · Database · Security · Deployment · Network Logs) — **والجسد الحي**: CI الحي الوحيد (ci.yml — Pipeline Events نمطاً) وBackend الحي 84py وcompose الخماسي (Runtime Logs نمطاً) وDatabase Audit Events (nexus-postgres) وIdentity Provider غير موصول (سلف 11.1.17) وCloud غير موجود (§27 سلفاً).

### 2) Structured Logging (§6.3) والمتطلبات (§6.4 — الحادية عشرية)

نموذج JSON الموحد (timestamp · level · service · event_type · actor_id · request_id · source · environment · outcome) — **"هذا نموذج بيانات توضيحي فقط، وليس سجلاً حقيقياً"** — والمتطلبات: Timestamp موحد · Structured Logging · **Correlation ID** (اتساق سلفي حرفي: LDW-008 والحقول الثمانية — D-111718) · اسم الخدمة والبيئة · تسجيل العمليات الحساسة · **منع تسجيل Passwords** · منع تسجيل Access Tokens · منع تسجيل API Secrets · إخفاء البيانات الشخصية الحساسة · سياسات الاحتفاظ · حماية السجلات من التعديل — **متسقة حرفياً مع السلفي ("يجب منع تسجيل كلمات المرور أو Tokens أو Secrets داخل السجلات" — §18.2 — D-111718 — لا flip — التطابق الموضوعي)**.

### 3) الجسد والاتساق

السجلات الأمنية السلفية (الأحداث الحادية عشرية والمتطلبات الثمانية — D-111718) أساس هذه الوثيقة — والمنظومة المركزية (Collectors والمخزن) غير منشأة (فحص آلي — §30 "إعداد Log Collectors" محظور حرفياً) — والاحتفاظ والإقامة بقرار ADR-111906 (Log Retention and Residency).

## الاعتماديات

[../security/security-logging-specification.md](../security/security-logging-specification.md) — D-111718 سلفاً · [security-event-taxonomy.md](security-event-taxonomy.md) — D-111904 · قرار ADR-111904.

## معايير القبول

AC-03 (توثيق Centralized Logging) وAC-05 (تحديد Structured Logging Schema) — المصادر والفئات والمتطلبات بالحرفية.

## المراجع

- [security-monitoring-specification.md](security-monitoring-specification.md) — D-111902 · [siem-evaluation.md](siem-evaluation.md) — D-111906 · قرارا ADR-111904 وADR-111906.
