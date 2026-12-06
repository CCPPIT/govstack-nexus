| **عنوان الوثيقة** | مواصفة معمارية المعاملات (Transaction Architecture) — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.8-TX-001 |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.7.8 |

## الغرض

تثبيت معمارية إدارة معاملات قاعدة البيانات الموثوقة — اتساق معاملي · Commit/Rollback مضبوطة · معالجة فشل متوقعة — بحيث تُنفذ العمليات التجارية وحدود واضحة مع سلامة البيانات.

## النطاق

- **يشمل:** تعريف المعاملة · خصائص ACID وحدودها · الموضع المعماري · القواعد البنيوية السبع.
- **لا يشمل:** تنفيذ بنية معاملات فعلية (§23 — D-34) · Outbox/Broker (تقييم TX-013).

## التفاصيل التقنية

### 1) المعاملة وحدود ACID

Database Transaction: مجموعة عمليات تُعامل **وحدة تنفيذ واحدة** — تنجح وفق شروطها (Commit) أو تُتراجع (Rollback) — مثال الخطة: إنشاء Government Service (سجل + إعدادات + متطلبات + حدث + حالة)؛ **إذا فشلت عملية أساسية يجب ألا تبقى القاعدة في حالة جزئية غير متسقة** (حرفياً §2.1).

**ACID** — الذرية (الجميع أو لا شيء) · الاتساق (قواعد السلامة) · العزل (تأثير المتزامن) · الاستمرارية (ضمانات القاعدة) — مع التحذير الحرفي: **ACID لا يعني أن العمليات الخارجية (بريد/API) تدخل تلقائياً ضمن المعاملة** (أساس TX-011).

### 2) الموضع المعماري

PRESENTATION → APPLICATION (**Use Case · Application Handler — Defines Transaction Boundary**) → TRANSACTION MANAGEMENT (Begin/Commit · Rollback/Savepoints) → REPOSITORIES (Django ORM Adapters) → POSTGRESQL — اتساق REP-010 (ملكية المعاملة للتطبيق) وADR-1073-011 (خيار A).

### 3) القواعد البنيوية السبع

Use Case يحدد حدود العملية التجارية · Infrastructure تنفذ تفاصيل Database Transaction · **Repository لا يمتلك Transaction مستقلة واسعة دون اتفاق معماري** · **Domain لا يعتمد Django Transaction API** · **لا External API Calls طويلة داخل Database Transaction** · Commit وRollback واضحتان · حالات الفشل والتزامن تُختبر (حرفياً §3.2).

### 4) الوضع المرجعي

المرجع `RegisterUserHandler`: تحقق قبل القاعدة حصراً ثم كتابة واحدة ذرّية ضمنياً (إدراج وحيد) — لا atomic صريح بعد؛ الحد المعاملي الصريح يتثبت مع أول Use Case متعدد الكتابات (D-34 — TX-002).

## الاعتماديات

- [ORM-011](../orm/transaction-management-standard.md) — معيار المعاملات المعتمد (10.7.3).
- [REP-010](../repository-implementation/transaction-ownership-specification.md) — ملكية حدود المعاملة.
- ADR-1078-001 · ADR-1078-002.

## معايير القبول

- AC-01: معمارية المعاملات موثقة (التعريف + الموضع + القواعد).
- AC-21: لا بنية معاملات فعلية (§23 مثبت بالفحص — D-34).

## المراجع

1. خطة MVB-PH10.7.8 (§1 الهدف · §2 الأساسيات · §3 المعمارية).
2. [repository-decisions](../repository/repository-decisions.md) — C-21 · D-34.
3. المرجع: `application/commands/register_user.py` + `ADR-1073-011`.
