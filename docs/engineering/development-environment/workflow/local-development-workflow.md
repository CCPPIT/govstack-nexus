# مواصفة سير عمل التطوير المحلي — Local Development Workflow Specification

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة سير العمل (LDW-001 — الخرج LDW-D01 · §1..§3) |
| **معرف الوثيقة** | MVB-PH11.1.8-LDW-001 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.8 — ضمن 11.1 |

## الغرض

توثيق سير عمل التطوير الموحد (§1..§3) — والمبدأ الأساسي الحاكم: **"One Project — One Consistent Development Workflow."** — والحرفية: **"لا ينبغي أن يحتاج المطور إلى تذكر عشرات الأوامر المختلفة أو تشغيل الخدمات يدوياً بطريقة غير منظمة"** — بجرد فعلي للجسد القائم.

## النطاق

الأهداف الاثنا عشر · الدورة المستهدفة · الطبقات السبع · الحالة الوضعية.

## التفاصيل التقنية

### 1) الأهداف الأساسية (§2 — LDW-001..012 بالمعرفات الحرفية)

LDW-001 Unified Workflow · LDW-002 Environment Validation · LDW-003 Service Orchestration · LDW-004 Startup Management · LDW-005 Readiness Validation · LDW-006 Development Commands · LDW-007 Testing Workflow · LDW-008 Logging Workflow · LDW-009 Error Diagnostics · LDW-010 Safe Shutdown · LDW-011 Data Protection · LDW-012 Developer Productivity.

### 2) الدورة المستهدفة (§3.1)

Developer → Repository → Environment Validation → Configuration Validation → Dependency Validation → Service Orchestration → Health & Readiness Checks → Development → Testing & Quality → Diagnostics & Monitoring → Safe Shutdown — إحدى عشرة محطة من المطور إلى الإيقاف الآمن.

### 3) طبقات سير العمل (§3.2 — بالحالة)

| Layer | Responsibility | الجسد القائم |
|---|---|---|
| Developer Interface | PowerShell / VS Code | الواجهة المعلنة — ps1 ×3 القائمة |
| Command Interface | Standard Project Commands | **Makefile (ROOT-011) + dev-commands.ps1** — واجهة موحدة قائمة |
| Environment Layer | Runtime and Dependency Checks | setup-dev.ps1 (فحص node/pnpm/python/git + exit 1) |
| Orchestration Layer | Docker Compose or Local Processes | docker-up/down + dev-up.ps1 (خطوات التشغيل الثلاث) |
| Service Layer | Frontend, Backend, Database | الخدمات المعلنة (compose الخمس) |
| Validation Layer | Health and Readiness Checks | healthchecks ×2 + /api/health/ |
| Quality Layer | Lint, Type Check, Tests | lint · typecheck · test · format:check (بوابة CI) |
| Observability Layer | Logs and Diagnostics | سجلات JSON → stdout (BE-013) + docker logs |

### 4) الحالة الوضعية (§24 الحرفية)

**Status: PROPOSED — PENDING APPROVAL** · **Implementation: NOT STARTED** · **Repository Inspection: REQUIRED — منجز** · **Workflow Scripts: NOT AUTHORIZED** · **Container Execution: NOT AUTHORIZED** — وقيود §24 الأحد عشر حصراً (لا سكربتات جديدة ولا تشغيل Docker ولا تعديل Repository — "كل هذه الأعمال تحتاج إلى موافقة تنفيذ مستقلة").

## الاعتماديات

[../developer-workflow.md](../developer-workflow.md) — سير العمل الأم · [developer-command-architecture.md](developer-command-architecture.md) — LDW-002 · [../containers/containerization-architecture.md](../containers/containerization-architecture.md) — 11.1.7.

## معايير القبول

AC-01 (توثيق دورة التطوير المحلية) — الدورة الإحدى عشرة والطبقات السبع بالجسد.

## المراجع

- [startup-orchestration-design.md](startup-orchestration-design.md) — LDW-005 · [shutdown-cleanup-design.md](shutdown-cleanup-design.md) — LDW-010.
- [../local-services/lifecycle-specification.md](../local-services/lifecycle-specification.md) — LS-011 (دورة الخدمات).
