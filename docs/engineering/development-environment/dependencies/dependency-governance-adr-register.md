# سجل قرارات حوكمة الاعتماديات — Dependency Governance ADR Register

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | سجل القرارات (DEP-017 — الخرج DEP-D17 · §22) |
| **معرف الوثيقة** | MVB-PH11.1.10-DEP-017 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.10 — ضمن 11.1 |

## الغرض

تسجيل قرارات حوكمة الاعتماديات (§22) — الخمسة عشر بحالة §22 الحرفية (PROPOSED) — **بإزاحة +10 موثقة**: معرفات §22 المعلنة (11201..11215) محجوزة بسلسلة 11.1.9 المسجلة (11198..11210) → قرارات هذه المرحلة **ADR-11211..11225** بلا دمج ولا إعادة ترقيم — وسلاسل السلف (11181..11197 لـ11.1.7/11.1.8) لم تتمس.

## النطاق

القرارات الخمسة عشر · الخريطة · الإزاحة.

## التفاصيل التقنية

### 1) سلسلة القرارات (§22 — بالإزاحة الموثقة)

| §22 المعلن | المسجل | القرار | الوثيقة |
|---|---|---|---|
| ADR-11201 | **ADR-11211** | JavaScript Package Manager | DEP-002 |
| ADR-11202 | **ADR-11212** | Python Dependency Manager | DEP-004 |
| ADR-11203 | **ADR-11213** | pnpm Workspace Governance | DEP-002 |
| ADR-11204 | **ADR-11214** | Python Lockfile Strategy | DEP-006 |
| ADR-11205 | **ADR-11215** | Dependency Versioning Policy | DEP-005 |
| ADR-11206 | **ADR-11216** | Lockfile Governance | DEP-006 |
| ADR-11207 | **ADR-11217** | Dependency Approval Policy | DEP-007 |
| ADR-11208 | **ADR-11218** | Package Registry Strategy | DEP-014 |
| ADR-11209 | **ADR-11219** | Vulnerability Scanning Strategy | DEP-009 |
| ADR-11210 | **ADR-11220** | License Compliance Policy | DEP-010 |
| ADR-11211 | **ADR-11221** | SBOM Standard | DEP-011 |
| ADR-11212 | **ADR-11222** | Dependency Update Automation | DEP-012 |
| ADR-11213 | **ADR-11223** | Internal Package Governance | DEP-014 |
| ADR-11214 | **ADR-11224** | CI Dependency Quality Gates | DEP-015 |
| ADR-11215 | **ADR-11225** | Supply Chain Security Controls | DEP-008 |

### 2) القالب الموحد (§22 — بالقائمة)

كل قرار يحمل: Context · Problem · Options · Decision · Consequences · Security Impact · Operational Impact · Approval Status — والسلسلة تمد القالب بالطبقات المعمولة (Decision Drivers · Risks · Testing Impact) — و**"جميع القرارات في هذه المرحلة PROPOSED"** — حالة §22 الحرفية: **PROPOSED ×15**.

### 3) الملفات المسجلة

docs/decisions/: ADR-11211-javascript-package-manager · ADR-11212-python-dependency-manager · ADR-11213-pnpm-workspace-governance · ADR-11214-python-lockfile-strategy · ADR-11215-dependency-versioning-policy · ADR-11216-lockfile-governance · ADR-11217-dependency-approval-policy · ADR-11218-package-registry-strategy · ADR-11219-vulnerability-scanning-strategy · ADR-11220-license-compliance-policy · ADR-11221-sbom-standard · ADR-11222-dependency-update-automation · ADR-11223-internal-package-governance · ADR-11224-ci-dependency-quality-gates · ADR-11225-supply-chain-security-controls.

## الاعتماديات

[dependency-readiness-report.md](dependency-readiness-report.md) — DEP-018 · [../architecture/repository/repository-decisions.md](../../../architecture/repository/repository-decisions.md) — C-41/D-54.

## معايير القبول

AC-16 (مراجعة جميع ADRs) — السلسلة الخماسية عشرة بالإزاحة الموثقة.

## المراجع

- [../adr-register.md](../adr-register.md) — سجل 11.1.8 · [../configuration/configuration-readiness-report.md](../configuration/configuration-readiness-report.md) — سجل 11.1.9.
