# ADR-1378: تكوين الأمن (Security Configuration)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-1378 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) — **حالة §21 الحرفية: Pending** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.4 — ضمن 11.1 |

## السياق (Context)

§18 الاثنا عشر والمبدأ الحاكم — **والقائم فعلاً**: production.py (DEBUG=False · SSL Redirect · HSTS سنة كاملة بالنطاقات الفرعية · كوكي جلسة وCSRF آمنة · nosniff · ALLOWED_HOSTS من البيئة حصراً) + CsrfViewMiddleware + إغلاق افتراضي DRF (IsAuthenticated) + permissions.py نقطة RBAC + CORS سياسة مستقبلية — والمصادقة الكاملة رهان IAM — و§21: Pending — و§25: Configuration Changes محظورة.

## بيان المشكلة (Problem)

أي تكوين أمني يُعتمد رسمياً وكيف تُدار الفجوات (JWT · CORS · RBAC الكامل) دون تعديل الآن؟

## محددات القرار (Decision Drivers)

المبدأ الحاكم حرفياً ("Backend هو مصدر الحقيقة النهائية للصلاحيات") · القائم الحي · §25 · متممة FE-014 (11.1.3).

## البدائل (Alternatives)

1. **تفعيل JWT/CORS الآن** — مرفوض: §25 + رهان IAM المعلن + "يضاف JWT في مرحلة المصادقة الفعلية" (تعليق base.py الحرفي).
2. **تخفيف الإغلاق الافتراضي** — مرفوض: يكسر IsAuthenticated الافتراضي القائم.
3. **تعزيزات إضافية فورية** — مرفوض: §25 — القائم الحي يوثق كما هو.

## القرار المقترح (Proposed Decision)

اعتماد التكوين القائم رسمياً (التعزيزات الست الإنتاجية + الإغلاق الافتراضي + CSRF) — **مع المبدأ الحاكم حرفياً** قيداً مستمراً — JWT وCORS الكامل وRBAC التفصيلي بقراراتها بعد IAM — التفصيل: [BE-016](../engineering/development-environment/backend/backend-security-specification.md).

## العواقب (Consequences)

إيجابية: أساس أمني حي معلن — المبدأ الحاكم موثق. سلبية: JWT/CORS معلقان برهانهما — Audit Logging الكامل بوحدة audit_governance المعلنة.

## المخاطر (Risks)

Insecure Configuration (**Critical** — §24) — القائم والقواعد الثماني (BE-010) يعالجان.

## الأثر الأمني (Security Impact)

هذا القرار هو الاستراتيجية — التعزيز الإنتاجي حي بلا قفزات.

## الأثر التشغيلي (Operational Impact)

production.py يطبق تلقائياً بنمط الإعدادات (ADR-1366).

## الأثر على الاختبار (Testing Impact)

DEBUG=False بالاختبار ("محاكاة سلوك الإنتاج") — سلوك الأمن مقيس.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §26). — التفصيل: [BE-016](../engineering/development-environment/backend/backend-security-specification.md).
