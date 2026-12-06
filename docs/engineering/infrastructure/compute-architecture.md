# مواصفات معمارية الحوسبة — Compute Architecture Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | معمارية الحوسبة (D-111602 — §6) |
| **معرف الوثيقة** | MVB-PH11.1.16-D-111602 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §28) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.16 — ضمن 11.1 |

## الغرض

توثيق موارد الحوسبة (§6) — بالحرفية الحاكمة: **"يجب تقييم أبسط نموذج يحقق المتطلبات المعتمدة"** — بجرد فعلي.

## النطاق

المكونات الستة · النماذج الخمسة · التوصية الحاكمة.

## التفاصيل التقنية

### 1) المكونات (§6.2) والجسد الحي

Frontend Runtime (تشغيل Next.js) · Backend Runtime (تشغيل Django / DRF) · Worker Runtime (Background Jobs عند الحاجة) · Scheduled Jobs · CI Runners (تنفيذ CI) · Monitoring Agents — **والجسد الحي**: Backend وWeb وCelery حاضرة بالcompose (nexus-backend/nexus-web/nexus-celery — سلف CON المجمد) وCI Runners فعلياً (GitHub Actions — ci.yml الوحيد) وWorkers وScheduled Jobs معرفة بلا Use Cases منفذة — وبلا موارد VM أو Cloud فعلاً (فحص آلي — §27).

### 2) نماذج النشر (§6.3 — الخمسة)

| Model | Advantages | Considerations |
|---|---|---|
| Virtual Machines | تحكم واسع | مسؤولية تشغيلية أكبر |
| Containers | قابلية النقل | تحتاج إدارة Runtime |
| Managed App Platform | إدارة أسهل | ارتباط بقدرات المزود |
| Serverless | توسع مرن لبعض الأحمال | قيود Runtime وExecution |
| Bare Metal | تحكم عالٍ | إدارة وصيانة أكبر |

### 3) التوصية الحاكمة (§6.4) والاتساق المعماري

**"يجب تقييم أبسط نموذج يحقق المتطلبات المعتمدة"** · **"لا يُنصح ببدء المشروع ببنية Microservices أو Kubernetes لمجرد أن المشروع عالمي"** · **"يمكن البدء بتطبيق Modular Monolith على موارد حوسبة مناسبة، مع فصل العمليات التي تحتاج تشغيلاً مستقلاً مثل Workers عند وجود Use Case حقيقي"** — **متسقة حرفياً مع المعمارية المعلنة سلفاً (Modular Monolith + DDD — README) وتقرير CON سلفاً (compose حي بلا Kubernetes) وحرفية §12.2 سلف 11.1.15 (تجنب Kubernetes دون مبرر — لا flip)** — وDocker Containers نمطاً النموذج المجسد (الصور مجمدة — بلا بناء — §28).

## الاعتماديات

[container-image-strategy.md](../development-environment/cicd/container-image-strategy.md) — الصور سلفاً · [../devops/docker-architecture-specification.md](../devops/docker-architecture-specification.md) — سلف DevOps · قرار ADR-111602.

## معايير القبول

AC-02 (تحديد Compute Architecture) — الستة والخمسة والتوصية بالحرفية.

## المراجع

- [../../../infrastructure/docker/docker-compose.yml](../../../infrastructure/docker/docker-compose.yml) — الحي · [infrastructure-architecture.md](infrastructure-architecture.md) — D-111601 · قرار ADR-111602.
