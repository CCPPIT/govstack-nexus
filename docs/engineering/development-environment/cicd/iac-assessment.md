# تقييم أدوات CI/CD والبنية ككود — CI/CD Tool Evaluation & IaC Assessment

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | تقييم الأدوات وIaC (D-111517 — §21 و§22) |
| **معرف الوثيقة** | MVB-PH11.1.15-D-111517 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §29) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.15 — ضمن 11.1 |

## الغرض

توثيق تقييم أدوات CI/CD (§21) واستراتيجية البنية ككود (§22) — **"يجب إجراء تقييم للأدوات وفق البنية المستهدفة، لا اختيار الأدوات لمجرد انتشارها"** — بالحالة الحرفية: **Selection Status: PENDING TECHNICAL EVALUATION** — بجرد فعلي.

## النطاق

الفئات العشر · نطاق IaC الثماني · الحوكمة الثمانية.

## التفاصيل التقنية

### 1) فئات التقييم (§21 — العشرة)

| Category | Candidates |
|---|---|
| CI/CD Platform | GitHub Actions, GitLab CI |
| Containerization | Docker |
| Container Registry | GHCR, Cloud Registry |
| Artifact Repository | Platform-Provided Registry, OCI Registry |
| Deployment Automation | Platform-Native Deployment, Ansible |
| Infrastructure as Code | Terraform, OpenTofu |
| Configuration Management | Environment Configuration Management |
| Image Security | Trivy |
| Image Signing | Cosign |
| SBOM | Syft, CycloneDX Tooling |
| Observability | OpenTelemetry-Compatible Stack |

— **والحالة الحرفية: "Selection Status: PENDING TECHNICAL EVALUATION"** — **والجسد الحي**: GitHub Actions فعلياً بالبنية (ci.yml) وDocker فعلياً (compose + Dockerfiles ×2 — سلف CON) — والبقية غير مثبتة (فحص آلي — §28).

### 2) نطاق IaC المحتمل (§22.1 و§22.2 — الثمانية)

IaC هي **"إدارة البنية التحتية باستخدام ملفات تعريفية قابلة للإصدار والمراجعة بدلاً من الاعتماد الكامل على التغييرات اليدوية"** — والنطاق المحتمل: Network Infrastructure · Compute Resources · Container Registry · Managed Database · Storage · Secrets Infrastructure · Monitoring Resources · Deployment Environments — والحوكمة الثمانية (§22.3): Infrastructure Change Review · State Management · Least Privilege · Secret Protection · Plan Review · Change Approval · Drift Detection · Recovery Planning.

### 3) الحرفية الحاكمة (§22.3) والجسد

**"لا يتم إدخال Terraform أو OpenTofu في المشروع تلقائياً. يجب أولاً اعتماد Hosting Strategy وتحديد الحاجة الفعلية إلى IaC"** — **والجسد الحي**: compose الوحيد الحي (سلف CON — بلا IaC فعلي) و**صفر ملفات Terraform/OpenTofu** (فحص آلي — §28: تنفيذ IaC محظور) — والقرار ADR-111519 (بعد Hosting Strategy — Stage 5 — §30 التدرج).

## الاعتماديات

[registry-evaluation.md](registry-evaluation.md) — Hosting Strategy · [../testing/automation/ci-security.md](../testing/automation/ci-security.md) — سلف الأدوات · قرار ADR-111519.

## معايير القبول

AC-20 (تقييم Infrastructure as Code) — العشرة والثماني والحرفية الحاكمة بالحالة الحرفية.

## المراجع

- [../containers/](../containers/) — Docker الحي · [acceptance-report.md](acceptance-report.md) — CI/CD Platform PENDING (§29) · قرار ADR-111519.
