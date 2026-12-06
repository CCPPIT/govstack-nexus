# تقييم البنية-ك-كود (Infrastructure as Code Assessment)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | تقييم البنية-ك-كود — المرشحون وشروط الاعتماد |
| **معرف الوثيقة** | MVB-PH11-DEV-017 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11 |

## الغرض

**"يتم تقييم Infrastructure as Code عندما تبدأ متطلبات البنية التحتية بالوضوح"** (حرفياً §18) — بالمرشحين الثلاثة وشروط الاعتماد السبعة.

## النطاق

**المرشحون حرفياً §18:** Terraform · OpenTofu · Ansible — **شروط الاعتماد السبعة حرفياً §18:** Infrastructure Scope · Cloud Strategy · Deployment Targets · State Management · Access Permissions · Security Requirements · Cost Implications.

## التفاصيل التقنية

**الأدلة الفعلية (فحص فعلي):** لا ملفات terraform/ansible/tofu بالمستودع (صفر — مجمد §25/D-43) — **البنية-ك-كود القائمة فعلياً**: docker-compose.yml (تجزيء التطوير المحلي بحاويات معرفة-كودا) + .github/workflows (سير عمل معرف-كودا) + سكربتات PowerShell (أتمتة معرفة-كودا) — مستوى التأسيس الحالي **لا يتطلب IaC سحابياً** (لا سحابة معتمدة — §25 حرفياً) — الاعتماد رهن الإجابة الصريحة على السبعة (خاصة Cloud Strategy وState Management) بقرار معماري مستقل ([ADR-1119](../../decisions/ADR-1119-infrastructure-as-code.md)) — **لا أداة تعتمد اليوم** (حرفياً §18).

## الاعتماديات

[DEV-008](docker-architecture-specification.md) — الحاويات · [ADR-1119](../../decisions/ADR-1119-infrastructure-as-code.md) · D-43.

## معايير القبول

- AC-17: البنية-ك-كود مراجعة (المرشحون + السبعة + الحالة الفعلية).
- الحالة: Proposed — Pending Approval (بوابة §26).

## المراجع

MVB-PH11 §18 · §25 · D-43.
