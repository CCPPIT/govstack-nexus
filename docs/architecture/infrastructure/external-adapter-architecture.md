# معمارية Adapters الخارجية (External Adapter Architecture)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | معمارية محولات التكامل الخارجي — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.7.1-DOC-12 |
| **الخرج المرتبط** | ARD-012 — External Adapter Architecture (ADR-1071-011) |
| **الإصدار / الحالة** | 1.0 — Proposed |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **المرحلة** | MVB-PH10.7.1 — مراجعة معمارية البنية التحتية |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |

## الغرض

اعتماد نمط Port/Adapter لعزل كل التكاملات الخارجية خلف واجهات — دون ربط Domain بـ SDK مزود معين.

## النطاق

- **يشمل:** النمط، أمثلة المزودين، القواعد الثماني، العلاقة بهيكل integrations/.
- **لا يشمل:** تنفيذ أي Adapter (10.7.12 أو مراحل GovStack).

## التفاصيل التقنية

### 1) النمط المعتمد (§15)

```
Application → Integration Contract (Port) → Infrastructure Adapter → External System
```
المزودون المرجعيون المستقبليون: GovStack Building Block Implementations · Identity Providers · Payment Providers · Messaging · Object Storage · Search Engines · AI Model Providers · Government Systems.

### 2) القواعد الثماني المعتمدة (10.7 §14)

1. لا External SDK داخل Domain إطلاقاً.
2. لا API Keys في Source Code (من البيئة حصراً — فحص الأسرار).
3. Timeouts إلزامية لكل استدعاء خارجي.
4. Retry بحذر (مسارات أسية محدودة — لا دوائر عمياء).
5. التعامل مع Rate Limits (تراجع وتحجيم).
6. سجل Correlation IDs مع كل استدعاء خارجي (متسق مع 10.5 DOC-09).
7. لا تكرار عمليات غير آمنة دون Idempotency.
8. فشل الأنظمة الخارجية يُعالج كفئة معروفة — لا فشل صامت.

### 3) العلاقة بهيكل المستودع

المحولات تنفذ في modules/*/infrastructure/external_services/ أو integrations/ (الهيكل من المرحلة 10) وفق طبيعة التكامل (وحدة خاصة مقابل Building Block عام) — العزل عن Domain عبر ACL موثقة في Context Map (10.6 DOC-04).

## الاعتماديات

- [../domain/context-map.md](../domain/context-map.md) · [../backend/backend-architecture.md](../backend/backend-architecture.md).

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| اعتماد External Adapter Strategy | النمط + المزودون + القواعد الثماني |

## المراجع

1. خطة MVB-PH10.7.1 (§15) وخطة 10.7 (§14).
2. [../../decisions/ADR-1071-011-external-adapters.md](../../decisions/ADR-1071-011-external-adapters.md).
