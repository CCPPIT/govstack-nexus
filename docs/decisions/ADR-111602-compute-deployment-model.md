# ADR-111602: نموذج نشر الحوسبة (Compute Deployment Model)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111602 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §28) — **حالة §23 الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.16 — ضمن 11.1 |

## السياق (Context)

§6.3 النماذج الخمسة (VMs · Containers · Managed Platform · Serverless · Bare Metal) والتوصية الحاكمة (§6.4): **"يجب تقييم أبسط نموذج يحقق المتطلبات المعتمدة"** — **والجسد الحي**: Containers فعلياً بنمط compose (سلف CON — الصور مجمدة بلا بناء) وCI فعلياً (Actions) — وصفر VMs أو Cloud (§27).

## بيان المشكلة (Problem)

أي نموذج حوسبة يُعتمد؟

## محددات القرار (Decision Drivers)

التوصية (أبسط نموذج يحقق المتطلبات) · §6.4 (لا Microservices/Kubernetes لمجرد العالمية · Modular Monolith) · الجسد (Containers فعلياً) · §27.

## البدائل (Options)

1. **Kubernetes فوراً** — مرفوض: §6.4 و§20.4 حرفياً — وOver-Engineering (§26).
2. **Serverless للمونوليث** — مرفوض: قيود Runtime وExecution (§6.3) — ومونوليث لا يتجزأ.
3. **VMs مباشرة بلا حاويات** — مرفوض: Containers حاضرة فعلاً بنمط compose — التراجع بلا مبرر.

## القرار المقترح (Proposed Decision)

نموذج **الحاويات-البسيطة**: Containers النموذج المجسد (الصور مجمدة سلفاً — بناؤها بقرار Stage 2 سلف 11.1.15) فوق بيئة مبسطة تقيَّم (VM مبدئياً أو Managed حسب Discovery — §29 Stage 1) — وModular Monolith المبدأ الحاكم — وWorkers المنفصلة عند Use Case حقيقي — والتفصيل: [D-111602](../engineering/infrastructure/compute-architecture.md).

## العواقب (Consequences)

إيجابية: استمرارية الحي — قابلية النقل (Portability — §4). سلبية: بلا نشر — القرارات بالمراحل.

## المخاطر (Risks)

Over-Engineering (§26) — Progressive Architecture تعالج.

## الأثر الأمني (Security Impact)

Secure Runtime (§16.1) وNon-Root بالصور (سلف §8.2 — لا flip).

## الأثر التشغيلي (Operational Impact)

compose الحي كما هو — النشر بقرار مستقبلي.

## الأثر على الاختبار (Testing Impact)

الحاويات الحية نمط بيئة الاختبار — والبناء بقراراته.

## حالة الاعتماد (Approval Status)

Proposed — Pending Approval (بوابة §28). — التفصيل: [D-111602](../engineering/infrastructure/compute-architecture.md).
