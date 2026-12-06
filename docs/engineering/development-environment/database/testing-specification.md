# مواصفة اختبار قاعدة البيانات — Database Testing Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة الاختبار (DBE-014 — §16) |
| **معرف الوثيقة** | MVB-PH11.1.5-DBE-014 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.5 — ضمن 11.1 |

## الغرض

توثيق بيئة اختبار قاعدة البيانات (§16) — بجرد فعلي: pytest-django حي على :memory: — دون إنشاء قواعد اختبار جديدة (§25).

## النطاق

أنواع الاختبار الثمانية §16.1 + متطلبات قاعدة الاختبار §16.2 (السبعة) + حوكمة البيانات §16.3 (الخمسة) — بجرد فعلي.

## التفاصيل التقنية

### 1) أنواع الاختبار الثمانية (§16.1) — الحالة الفعلية

| Test Type | الغرض | الحالة |
|---|---|---|
| Connection Testing | Verify Connectivity | ضمنية — :memory: بلا اتصال خارجي (عزل أقصى) |
| ORM Testing | Verify Persistence Behavior | **حية** — repositories Django باختبارات الوحدة (22) |
| Migration Testing | Verify Schema Changes | **حية** — pytest-django يطبق 0001_initial على :memory: كل جلسة |
| Transaction Testing | Verify Transaction Behavior | ضمنية بمعاملات pytest-django — التعميم بقرار ADR-1388 |
| Constraint Testing | Verify Integrity | ضمنية عبر قيود النموذج — التعميم بقرار |
| Query Testing | Verify Query Correctness | حية جزئياً (repositories) — التعميم بقرار |
| Isolation Testing | Verify Test Isolation | **حية** — تنظيف الحالة تلقائي بكل جلسة |
| Backup Restore Testing | Verify Recovery | معلقة — بقرار ADR-1393 (لا نسخ الآن) |

### 2) متطلبات قاعدة الاختبار السبعة (§16.2) — كلها منفذة فعلاً

قاعدة منفصلة للاختبارات → **SQLite :memory: منفصلة حصراً** (تطوير PostgreSQL — اختبار SQLite: فصل محكم بلا خادم) · بيانات اصطناعية → كائنات الاختبارات البرمجية · منع بيانات الإنتاج → لا قاعدة إنتاج أصلاً + :memory: عابرة · تنظيف الحالة → تُنشأ وتُحذف مع كل جلسة (تعليق testing.py الحرفي) · قابلية تكرار → نفس النتيجة بكل تشغيل (22 passed مستقر) · التحقق من Migrations → تلقائياً عند إنشاء قاعدة الاختبار · اختبار Constraints وTransactions → ضمنية عبر pytest-django — التعميم بقرار.

### 3) حوكمة بيانات الاختبار (§16.3) — الخمسة

Synthetic · Non-Sensitive · Reproducible · Isolated · Documented — والقائمة: MD5PasswordHasher ("للاختبارات فقط وليس الإنتاج") + كائنات برمجية — Factory Boy مرشحة مستقبلاً بقرار ADR-1396 (Proposed — Test Data Strategy) بعد Compatibility Review (§16.2 — BE-014).

## الاعتماديات

[environment-isolation-specification.md](environment-isolation-specification.md) · [../backend/testing-specification.md](../backend/testing-specification.md) — BE-014 · قراري ADR-1388/1396.

## معايير القبول

AC-16 (استراتيجية الاختبار موثقة) — الثمانية والسبع والخمسة بجرد فعلي — تخفيف Database Test Contamination (High).

## المراجع

- [restore-policy.md](restore-policy.md) · [migration-governance.md](migration-governance.md) · [database-readiness-report.md](database-readiness-report.md).
