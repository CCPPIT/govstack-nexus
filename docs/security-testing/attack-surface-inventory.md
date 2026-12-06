# سجل سطح الهجوم — Attack Surface Inventory

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | سجل سطح الهجوم (D-111804 — §6) |
| **معرف الوثيقة** | MVB-PH11.1.18-D-111804 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.18 — ضمن 11.1 |

## الغرض

توثيق سطح الهجوم وسجله (§6) — الفئات العشرية وحقول السجل والحد — بجرد فعلي.

## النطاق

الفئات العشرية · السجل الحادي عشري · الحد السباعي.

## التفاصيل التقنية

### 1) فئات سطح الهجوم (§6.1 — العشرية)

Web (Login · Forms · Uploads) · API (REST Endpoints) · Identity (Authentication · Sessions) · Network (Public Ports · Ingress) · Infrastructure (Servers · Containers) · Data (Databases · Object Storage) · Integration (External APIs · Webhooks) · Supply Chain (Dependencies · Build Tools) · Administrative (Admin Portals · Privileged APIs) · AI (Prompts · Tools · Model Integrations).

### 2) حقول السجل (§6.2 — الحادية عشرية) والحرفية

Component Name · Interface · Exposure Level · Authentication Requirement · Authorization Requirement · Data Classification · External Dependencies · Threat Scenarios · Security Controls · Test Coverage · Owner — لكل نقطة دخول — والسجل إطار المراجعة (Gate 2 — §37).

### 3) تقليل سطح الهجوم (§6.3 — السبعة) والجسد الحي

تعطيل الواجهات غير المستخدمة · تقليل الخدمات المكشوفة · إزالة الصلاحيات غير الضرورية · تقليل Dependencies غير المستخدمة · منع الوصول العام لبيانات · حصر الاتصالات الخارجية · **"فصل Administrative Interfaces عن Public Interfaces"** — **والجسد الحي**: سطح الهجوم الفعلي محدود بالجرد (ci.yml الوحيد · compose بخمس خدمات محلية بports localhost · واجهات backend بالوحدة الحية — ولواجهات REST الفعلية بلا نشر عام — §27 سلفاً) — والفصل السلفي (Admin/Public — نمط سلاسل RBAC) — وصفر سجل نقاط فعلي مقيس (النقاط التصورية بالبوابة — "ليست نتائج فعلية").

## الاعتماديات

[data-flow-diagrams.md](data-flow-diagrams.md) — D-111805 · [../security/network-security-specification.md](../security/network-security-specification.md) — D-111713 · قرار ADR-111803.

## معايير القبول

AC-03 (توثيق Attack Surface) — العشرية والسجل والسبع بالحرفية.

## المراجع

- [stride-analysis.md](stride-analysis.md) — D-111803 · [../engineering/infrastructure/network-architecture.md](../engineering/infrastructure/network-architecture.md) — §7.5 سلفاً · قرار ADR-111803.
