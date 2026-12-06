| **عنوان الوثيقة** | متطلبات الأمن والعزل (Security & Isolation Requirements — UoW) — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.9-UOW-015 |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |
| **المرحلة** | MVB-PH10.7.9 |

## الغرض

تثبيت متطلبات الأمن الثمانية لوحدات العمل — والقاعدة الحاكمة: لا Singleton تحتفظ بحالة بين الطلبات.

## النطاق

- **يشمل:** المتطلبات الثمانية · القاعدة الحاكمة · النطاق والعمر.
- **لا يشمل:** عزل multi-tenant فعلي (§22 — D-27) · تنفيذ (D-35).

## التفاصيل التقنية

### 1) المتطلبات الثمانية

**Request Isolation** · **Tenant Isolation** (جاهزية — تفعيل D-27) · **Organization Ownership** · **Scoped Repository Access** (UOW-007) · **Safe Transaction Lifecycle** (TX-004) · **No Shared Mutable State** · **No Cross-Request Unit of Work Reuse** · **Controlled Database Connections** (ADR-1072-007) (حرفياً §14).

### 2) القاعدة الحاكمة

**يجب ألا تكون Unit of Work Singleton يحتفظ بحالة Request أو Aggregates بين طلبات المستخدمين — كل وحدة عمل يجب أن يكون لها Scope وعمر محددان** (حرفياً §14) — anti-pattern §17: مشاركة UoW بين Requests محظورة — اتساق UOW-009 §2 (لا خريطة هوية عابرة للطلبات).

### 3) الربط الأمني

اتساق المنصة: حجب 10.2/10.5 (اتصالات مضبوطة · لا حساسيات بالسجلات TX-019) · ملكية السياقات (C-17) · المستودع ليس بديلاً عن الترخيص (REP-016 — وحدته كذلك) · أمن المعاملات (TX-016 — حدود المدة والاستثناءات الآمنة).

## الاعتماديات

- [DOC-09](../infrastructure/security-standards.md) — معايير الأمن المعتمدة.
- [TX-016](../transaction/transaction-security-requirements.md) — أمن المعاملات المرافق.
- ADR-1079-014 · D-27 · D-35.

## معايير القبول

- AC-14: متطلبات الأمن والعزل محددة (الثمانية + القاعدة).
- AC-19: صفر tenant بالوحدات مثبت آلياً (§22).

## المراجع

1. خطة MVB-PH10.7.9 (§14 أمن UoW).
2. [repository-decisions](../repository/repository-decisions.md) — D-27 · C-22 · D-35.
3. [UOW-016](unit-of-work-testing-plan.md) — لا UoW State مشترك بين Requests (اختبار معماري).
