# توافق Windows وWSL2 — Windows/WSL2 Compatibility Assessment

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | توافق Windows/WSL2 (CON-012 — الخرج CON-D12 · §14) |
| **معرف الوثيقة** | MVB-PH11.1.7-CON-012 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.7 — ضمن 11.1 |

## الغرض

توثيق تقييم التوافق مع بيئة Windows + VS Code + PowerShell (§14) — بالحرفيتين الحاكمتين: **"لا يُفترض أن WSL2 مفعّل أو أن Docker Desktop مثبت"** و**"ولا يجوز تفعيل WSL2 أو تغيير إعدادات النظام دون موافقة صريحة"** — دون أي تثبيت أو تفعيل (§23).

## النطاق

المجالات الثمانية · مقارنة WSL2 · السلف المرجعي.

## التفاصيل التقنية

### 1) مجالات التقييم الثمانية (§14.1 — بالحالة)

| Area | Required Evaluation | الحالة |
|---|---|---|
| Docker Desktop | Installation and Licensing Conditions | **Under Evaluation** — بلا تثبيت (ADR-11172) |
| WSL2 | Compatibility and Resource Requirements | **بلا تفعيل** — لا يُفترض (ADR-11173) |
| Filesystem | Bind Mount Performance | تقييم §8.3 (CON-007) — بالقياس |
| Networking | Host-to-Container Access | المنافذ الأربعة المعلنة + تقييد النشر (CON-006) |
| PowerShell | Compose Command Compatibility | أمرا up/down القائمان متسقان — توثيق §18 |
| VS Code | Container Development Workflow | تقييم Dev Containers — بلا إضافات |
| File Watching | Next.js and Django Reload Behavior | تقييم مع Bind Mounts (Windows vs WSL2) |
| Permissions | Linux/Windows File Permission Differences | تقييم بالقياس — بلا تعديل نظام |

### 2) مقارنة WSL2 (§14.2 — المقارنات الحرفية)

تشغيل المشروع من **Windows Filesystem** مقابل تشغيله داخل **WSL2 Filesystem** · أداء Bind Mounts (الأول أدنى تاريخياً عبر 9P — القرار بالقياس الفعلي) · استهلاك الذاكرة (تخصيص WSL2) · توافق أدوات التطوير (corepack/pnpm · venv) — **بلا افتراضات**: كلا المسارين خياران موثقان حتى القياس.

### 3) السلف المرجعي

WSA-011.2 (Device Audit — قياس الموارد معلق) · DBE-003 (استضافة القاعدة: Native Windows / WSL2 / Docker — **PENDING DECISION** حرفياً) — وقرار ADR-11173 يمتد على السلف: الحسم المقترن بقياس فعلي وموافقة صريحة — **"ولا يجوز تفعيل WSL2 أو تغيير إعدادات النظام دون موافقة صريحة"** (حرفياً — قيد مطلق).

### 4) الاستراتيجية المستهدفة

مسار التقييم قبل الاعتماد: (1) قياس الأداء بالمسارين (Windows FS · WSL2 FS) — (2) مراجعة الترخيص — (3) قرار ADR-11172/11173 معتمد — (4) تثبيت معتمد فقط — بأي ترتيب لا يسبق الموافقة الصريحة.

## الاعتماديات

[docker-runtime-evaluation.md](docker-runtime-evaluation.md) — CON-002 · [../workstation/operating-system-architecture.md](../workstation/operating-system-architecture.md) — WSA · قرار ADR-11172/11173.

## معايير القبول

AC-14 (تقييم Windows Compatibility) — الثمانية بالحالة · AC-15 (تقييم WSL2) — المقارنات والحرفيتان.

## المراجع

- [../database/hosting-strategy.md](../database/hosting-strategy.md) — DBE-003 · [containerization-architecture.md](containerization-architecture.md).
