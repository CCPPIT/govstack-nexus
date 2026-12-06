# ADR-11110: اعتماديات الخدمات المحلية (Local Service Dependencies)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11110 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §22) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1 — ضمن MVB-PH11 |

## السياق (Context)

§9 حرفياً: PostgreSQL Proposed · Redis Optional · Celery Optional · Object Storage Pending · Search Future Evaluation · Mail Future Evaluation — **"يجب عدم تشغيل خدمات غير مطلوبة لمجرد أنها شائعة في المشاريع الكبيرة"**.

## بيان المشكلة (Problem)

أي الخدمات تبقى قائمة وأيها مؤجل، وكيف يمنع زحف خدمات "الشائعة" بلا حاجة؟

## محددات القرار (Decision Drivers)

Simplicity First (§2) · عرف 10.8 (Celery وRedis مرشحان غير إلزاميين) · §3 المرحلة 11 (Redis/Celery فقط بحاجة تشغيلية) · §21.

## البدائل (Alternatives)

1. **إضافة MinIO/MailHog/Elasticsearch استباقياً** — مرفوضة: بلا حاجة مثبتة — تخالف الحرفية §9.
2. **إلغاء Redis القائمة** — مرفوض: تكامل celery[redis] المعلن بالقيود وenv يفترضها — بلا ضرر قائم.
3. **عامل Celery دائم محلياً** — مرفوض: TASK_ALWAYS_EAGER يغطي الاختبار — العامل الدائم بحاجة مثبتة.

## القرار المقترح (Proposed Decision)

الخدمتان الحاويتان (PostgreSQL · Redis) كما هما — Celery اعتمادية بلا خدمة compose دائمة (EAGER بالاختبار) — Object Storage/Search/Mail بقيتها Pending/Future Evaluation بplaceholders هيكلية — **أي خدمة جديدة = حاجة مثبتة + مراجعة توافق + قرار ADR** — التفصيل: [DEA-006](../engineering/development-environment/local-services-architecture.md).

## العواقب (Consequences)

إيجابية: بيئة خفيفة وصريحة النية (كل خدمة لها سبب). سلبية: إعادة تقييم عند أول حاجة فعلية — مسار موثق.

## المخاطر (Risks)

زحف تدريجي لخدمات غير مبررة — الحرفية والمحقق (§21) يجمّدان.

## الأثر الأمني (Security Impact)

كل خدمة إضافية = سطح هجوم إضافي — التقتير يقلصه.

## الأثر التشغيلي (Operational Impact)

بلا خدمات زائدة للمراقبة أو التحديث.

## الأثر على الاختبار (Testing Impact)

الاختبارات بلا خدمات خارجية نهائياً — ثبات وأداء.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §22). — التفصيل: [DEA-006](../engineering/development-environment/local-services-architecture.md).
