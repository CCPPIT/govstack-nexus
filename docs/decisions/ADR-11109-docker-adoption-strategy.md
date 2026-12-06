# ADR-11109: استراتيجية تبنّي Docker (Docker Adoption Strategy)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-11109 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §22) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1 — ضمن MVB-PH11 |

## السياق (Context)

§10: "Docker هو خيار مقترح لتوحيد تشغيل الخدمات" — والفعلي: compose بأربع خدمات (postgres · redis · backend · web) بhealthchecks وservice_healthy وDockerfileان و.dockerignore — وKubernetes خارج النطاق التأسيسي حرفياً (§9 المرحلة 11).

## بيان المشكلة (Problem)

أي نطاق لتبنّي Docker: كل-شيء-بحاوية أم خدمات-حرض فقط؟ وكيف يبقى غير مفروض؟

## محددات القرار (Decision Drivers)

§10 حرفياً ("لا يتم فرض Docker على المطور إذا كانت هناك حاجة مبررة لتشغيل مكون محلياً خارج الحاويات") · السكربتات الأصلية (runserver/hot-reload) قائمة · §21 (لا تعديل compose).

## البدائل (Alternatives)

1. **كل-شيء-بحاوية إلزامياً** — مرفوض: يخالف حرفية عدم الفرض ويحجم hot-reload الأصلي.
2. **Kubernetes محلي (minikube/k3d)** — مرفوض: خارج النطاق حرفياً وبلا حاجة مثبتة.
3. **إلغاء Docker كلياً** — مرفوض: يهدم توحيد الخدمات وفحص الجاهزية القائم.

## القرار المقترح (Proposed Decision)

Docker لتغليف الخدمات المحلية (قاعدة + كاش) كما هو، مع بقاء المسار الأصلي (backend runserver مباشر) بديلاً مشروعاً كاملاً — الاختيار للمطور وفق حاجته المبررة — أي حاوية جديدة (worker · object storage) تسبقها حاجة مثبتة وقرار معتمد — التفصيل: [DEA-007](../engineering/development-environment/docker-architecture.md).

## العواقب (Consequences)

إيجابية: بيئة خدمات متطابقة وصعود بأمر واحد. سلبية: مساران تشغيليان يتطلبان توثيقاً مزدوجاً (موثق بDEA-010).

## المخاطر (Risks)

اختلاف سلوك hot-reload بين الحاوية والأصلي — التقييم الثماني يوثقه (Windows Filesystem Performance).

## الأثر الأمني (Security Impact)

صور Alpine رسمية + .dockerignore + env_file بلا أسرار ملتزمة — Image Security Review دوري مستقبلي.

## الأثر التشغيلي (Operational Impact)

docker:up/docker:down موحدان بpackage.json وMakefile.

## الأثر على الاختبار (Testing Impact)

الاختبارات لا تعتمد Docker إطلاقاً (SQLite :memory:) — استقلالية كاملة.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §22). — التفصيل: [DEA-007](../engineering/development-environment/docker-architecture.md).
