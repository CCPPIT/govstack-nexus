# ADR-111705: السياسات السياقية ومحرك السياسات (ABAC and Policy Engine)

| الحقل | القيمة |
|---|---|
| **معرف القرار** | ADR-111705 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval — **حالة الحرفية: PROPOSED** |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **التاريخ** | 2026-12-04 |
| **المرحلة** | MVB-PH11.1.17 — ضمن 11.1 |

## السياق (Context)

§7.2 المثال المعلن (Technical Reviewer + Under Review + assigned_reviewer_id == user.id + **organization_id != provider_organization_id** — فصل المصالح) و§7.3: **"Policy Engine لتقييم السياسات المعقدة عند الحاجة"** — و§12.3: **"تقييم خيارات Policy Engine مثل Open Policy Agent (OPA) عند وجود احتياج حقيقي لسياسات مركزية معقدة"** — **والجسد**: صفر Engine مثبت (فحص آلي).

## بيان المشكلة (Problem Statement)

أي نموذج ABAC ومحرك سياسات يُعتمد؟

## محددات القرار (Decision Drivers)

الحرفية (Engine مشروط — "عند الحاجة" و"عند وجود احتياج حقيقي") · فصل المصالح بالشرط الرابع · Cross-Tenant Data Exposure خطر Critical (R-111704) · نمط التقييم المؤجل السلفي (لا flip).

## البدائل (Options Considered)

1. **OPA فوراً** — مرفوض: الحرفية مشروطة حرفياً ("عند وجود احتياج حقيقي لسياسات مركزية معقدة") — و§27.
2. **ABAC بلا RBAC** — مرفوض: §7.3 ("RBAC لتحديد الأدوار الأساسية" أولاً) — والسياق فوق الأدوار لا بدله.
3. **بلا سياسات سياقية** — مرفوض: Cross-Tenant Data Exposure خطر Critical — وObject-Level Authorization مطلوب.

## القرار (Decision) والمسوغة (Rationale)

نموذج **ABAC-فوق-الRBAC-المحلي**: ABAC بسياسات السياق (المثال الحرفي نمطاً — فصل المصالح شرط قسر) — والتقييم محلياً بالBackend (identity_access — Clean Architecture) — وPolicy Engine مركزي (OPA نمطاً) عند احتياج حقيقي موثق فقط (الحرفية) — والاختبار بنمط سلاسل الرفض السلفية — التفصيل: [D-111706](../security/abac-policy-specification.md).

## العواقب الأمنية (Security Consequences)

إيجابية: سياسات دقيقة بفصل مصالح — لا وصول عابر للمؤسسات. سلبية: بلا Engine — التقييم داخل الخدمات مؤقتاً.

## العواقب التشغيلية (Operational Consequences)

identity_access الحية كما هي — OPA بقرار مستقبلي.

## الحالة (Status) ومالك الاعتماد (Approval Owner)

Proposed — Pending Approval. — Approval Owner: فريق هندسة GOVSTACK NEXUS — التفصيل: [D-111706](../security/abac-policy-specification.md).
