# Infrastructure Control Catalog — فهرس ضوابط البنية التحتية

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | فهرس الضوابط (D-112209 — §12) |
| **معرف الوثيقة** | MVB-PH11.1.22-D-112209 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.22 — ضمن 11.1 |

## الغرض

توثيق الضوابط العشرين المقترحة — بجرد فعلي — **"هذه ضوابط مقترحة تحتاج إلى مواءمتها مع المتطلبات الفعلية ونطاق التطبيق"** (§12 حرفياً).

## النطاق

الضوابط IC-001..020 · الاتساق السلفي.

## التفاصيل التقنية

### 1) الضوابط (§12 — العشرون)

| Control ID | Control | Requirement |
|---|---|---|
| IC-001 | Encryption at Rest | تشفير البيانات المخزنة |
| IC-002 | Encryption in Transit | حماية الاتصالات |
| IC-003 | IAM Least Privilege | الحد الأدنى للصلاحيات |
| IC-004 | MFA | المصادقة متعددة العوامل |
| IC-005 | Network Segmentation | فصل الشبكات |
| IC-006 | Backup Protection | حماية النسخ الاحتياطية |
| IC-007 | Immutable Backup | حماية النسخ من التعديل عند الحاجة |
| IC-008 | Logging | تسجيل الأحداث المطلوبة |
| IC-009 | Resource Ownership | تحديد مالك المورد |
| IC-010 | Resource Tagging | توحيد الوسوم |
| IC-011 | Environment Isolation | عزل البيئات |
| IC-012 | Approved Images | استخدام صور معتمدة |
| IC-013 | Vulnerability Management | إدارة الثغرات |
| IC-014 | Secrets Protection | حماية الأسرار |
| IC-015 | Data Residency | الالتزام بموقع البيانات |
| IC-016 | Change Approval | اعتماد التغييرات |
| IC-017 | Database Protection | حماية قواعد البيانات |
| IC-018 | Audit Integrity | حماية سجلات التدقيق |
| IC-019 | Network Exposure | ضبط التعرض الخارجي |
| IC-020 | Recovery Readiness | التحقق من جاهزية التعافي |

### 2) الاتساق السلفي

IC-001/002 متسقة مع سلاسل التشفير السلفية (TLS والمخزن الخماسي وفصل المفاتيح — لا flip) · IC-006/007 مع 3-2-1-1-0 والنسخ غير القابلة للتعديل (D-112011 resilience — لا flip) · IC-014 مع "الأسرار لا تُخزن في Git حتى لو كان المستودع خاصاً" (D-112211) و"يجب التعامل مع الأسرار ومفاتيح التشفير بطريقة مستقلة وآمنة" (سلف — D-112010 resilience — لا flip) · IC-015 مع السيادة الحكومية (D-112023 — لا flip) · IC-018 مع Immutable Audit Records ونمط STRIDE السلفي (لا flip) · IC-020 مع Recovery Testing: NOT PERFORMED (سلف — لا flip).

### 3) الجسد الفعلي

الضوابط مقترحة موائمة لاحقاً حرفياً — لا ضوابط منفذة (فحص آلي — §29 يحظر) — والخطر المعالج بكل ضابط بنموذج D-112208 (الحقل Risk).

## الاعتماديات

[infrastructure-compliance-framework.md](infrastructure-compliance-framework.md) — D-112208 · [../resilience/backup-policy.md](../resilience/backup-policy.md) — سلف النسخ (لا flip) · [../security/key-management-specification.md](../security/key-management-specification.md) — سلف مفاتيح التشفير.

## معايير القبول

AC-09 (إعداد Infrastructure Control Catalog — العشرون بالمواءمة الحرفية والاتساق السلفي).

## المراجع

- [infrastructure-governance-architecture.md](infrastructure-governance-architecture.md) — D-112201 · [../resilience/resilience-risk-register.md](../resilience/resilience-risk-register.md) — سلف المخاطر · قرار ADR-112209.
