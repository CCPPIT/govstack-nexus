# مواصفة شبكة الخدمات المحلية — Networking Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة الشبكة (LS-010 — §12) |
| **معرف الوثيقة** | MVB-PH11.1.6-LS-010 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.6 — ضمن 11.1 |

## الغرض

توثيق التواصل بين الخدمات المحلية (§12) — **"لا يتم اعتماد أرقام منافذ أو فتح منافذ خارجية قبل مراجعة البيئة الفعلية"** (حرفياً) — دون فتح منافذ جديدة (§24).

## النطاق

التواصل المنطقي §12.2 + المتطلبات السبعة §12.3 — بجرد فعلي للشبكة القائمة.

## التفاصيل التقنية

### 1) التواصل المنطقي (§12.2) — القائم يطابق الرسم

Developer Workstation → Next.js + Django → (من Django): PostgreSQL · Redis (→ Worker → Object Storage) · Email Service — والفعلي: شبكة compose داخلية واحدة — الخدمات تتصل بأسماء الخدمات (POSTGRES_HOST=postgres · redis://redis:6379 — تجاوزات بيئة الحاويات الحرفية) والمضيف عبر المنافذ المعلنة.

### 2) المتطلبات السبعة (§12.3) — الحالة الفعلية

| المتطلب | القائم |
|---|---|
| Explicit Service Ports | معلنة فعلاً: 5432 (postgres) · 6379 (redis) · 8000 (backend) · 3000 (web) — تعليقات compose |
| Localhost Binding Where Appropriate | المنافذ الأربعة مربوطة بكل الواجهات حالياً ("5432:5432" بلا بادئة host) — **الفجوة الموثقة**: الربط localhost-الحصري (127.0.0.1:) بقرار ADR-1426 مع 11.1.7 (Configuration Changes NOT AUTHORIZED الآن) |
| Service-to-Service Networking | شبكة compose الافتراضية الداخلية — أسماء الخدمة hostnames — منفذة |
| Port Conflict Prevention | المنافذ القياسية المعلنة + التشخيص الخمسي (netstat — DBE-017) |
| Network Isolation | الحاويات معزولة بشبكة المشروع (govstack-nexus-dev) — منفذ |
| Service Discovery Strategy | أسماء خدمات compose — منفذ (POSTGRES_HOST=postgres حرفياً) |
| Secure Credential Handling | env من .env (env_file) — بلا أسرار بالتكوين المعلن |

### 3) الحدود

**"لا يتم اعتماد أرقام منافذ أو فتح منافذ خارجية قبل مراجعة البيئة الفعلية"** — والمنافذ القائمة (الأربعة) موثقة كما هي بلا تعديل (§24: فتح منافذ الشبكة محظور) — أي منفذ جديد خدمة جديدة (حرفياً بقرار).

## الاعتماديات

[lifecycle-specification.md](lifecycle-specification.md) · [security-specification.md](security-specification.md) · قرار ADR-1426 · [../database/windows-workflow.md](../database/windows-workflow.md) — التشخيص الخمسي.

## معايير القبول

AC-10 (استراتيجية الشبكة موثقة) — السبعة بالحالة والفجوة الموثقة.

## المراجع

- [../docker-architecture.md](../docker-architecture.md) — بنية الحاويات الأم · [../backend/developer-workflow.md](../backend/developer-workflow.md) — BE-017.
