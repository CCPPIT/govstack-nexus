# استراتيجية التشغيل المتوازي واختيار الاختبارات — Test Parallelization & Selection Strategy

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | التوازي والاختيار (D-111413 — §10 و§16) |
| **معرف الوثيقة** | MVB-PH11.1.14-D-111413 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.14 — ضمن 11.1 |

## الغرض

توثيق تقليل مدة الاختبارات بالتوازي (§10) واختيار الاختبارات المناسبة لكل تغيير (§16) — **"مع ضمان عدم التضحية بالتغطية الحرجة"** — بجرد فعلي.

## النطاق

النموذج · القواعد السبع · الـSharding · الاستراتيجيات الست · الحرفيات.

## التفاصيل التقنية

### 1) نموذج التوازي (§10.2) والقواعد السبع (§10.3)

CI Test Pipeline → Workers (Frontend Unit ‖ Backend Unit ‖ API Contract) → Result Merge → Quality Gate — والقواعد: فصل الاختبارات المستقلة · **"تجنب مشاركة بيانات قابلة للتعديل بين الاختبارات"** · **"توفير قاعدة بيانات اختبار معزولة عند الحاجة"** · تجنب تعارض الملفات المؤقتة · ضبط Workers وفق موارد CI · **"تجميع نتائج Coverage بصورة صحيحة"** · منع تكرار التنفيذ غير الضروري — **متسقة حرفياً مع المطلق السلفي ("لا يجوز تشغيل اختبارات متوازية على قاعدة بيانات مشتركة دون ضمان عزل" — §17.3 سلفاً)**.

### 2) الـSharding (§10.4 — الخمسة) والحرفية

Shard 1 Frontend Unit · Shard 2 Backend Unit · Shard 3 Backend Integration · Shard 4 API Contract · Shard 5 E2E — **والحرفية الحاكمة: "يجب أن تعتمد استراتيجية التقسيم على قياس زمن التنفيذ الفعلي، لا على افتراض أن زيادة عدد Workers تعني دائماً أداءً أفضل"** — **والجسد الحي: التوازي الحالي بطبيعة البنية** (turbo يشغل vitest الحزم بالتوازي فعلاً · pytest تسلسلي على :memory:) — والتوسع بقرار ADR-111414.

### 3) استراتيجيات الاختيار (§16.2 — الستة) والأمثلة (§16.3 — الستة)

Changed Files (Fast Feedback) · Dependency-Based (Impact Analysis) · Risk-Based (Critical Changes) · Full Regression (Scheduled/Release) · Smoke Testing (Early Validation) · Contract-Based (API Changes) — والأمثلة: Authentication→Auth Tests · Authorization→RBAC Tests · Product Workflow→Workflow Tests · API Schema→Contract Tests · Database Persistence→Repository وIntegration Tests · **RTL Components→UI وRTL Tests** (اتساق مبدأ RTL — D-111403) — **والحرفية الحاكمة: "يجب ألا يؤدي Test Selection إلى إسقاط اختبارات الأمان أو الاختبارات الحرجة من دون موافقة واضحة"**.

## الاعتماديات

[ci-testing-pipeline-specification.md](../ci-testing-pipeline-specification.md) — §17.3 السلفي · [ci-pipeline-architecture.md](ci-pipeline-architecture.md) — D-111408 · قرار ADR-111414/111415.

## معايير القبول

AC-15 (تحديد Parallelization Strategy) — القواعد والSharding بالحرفية · AC-16 (تحديد Test Selection Strategy) — الستة والأمثلة والحرفية المنعّة.

## المراجع

- [../../../../../turbo.json](../../../../../turbo.json) — التوازي الحي (turbo) · [pipeline-performance.md](pipeline-performance.md) — D-111415 · قرار ADR-111414/111415.
