# مواصفة معمارية محطة عمل المطور — WSA (Workstation Architecture Specification)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | مواصفة معمارية محطة عمل المطور — الوثيقة الأم |
| **معرف الوثيقة** | MVB-PH11.1.2-WSA-001 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.2 — ضمن 11.1 (معتمدة ببوابة §22) وضمن MVB-PH11 (معتمدة ببوابة §26) |

## الغرض

الهدف الحرفي §1: **"تصميم Developer Workstation Architecture موحدة واحترافية تدعم تطوير GOVSTACK NEXUS"** — **والنتيجة المطلوبة هي Workstation Architecture Specification تحدد مكونات الجهاز، مسؤولياتها، علاقاتها، متطلباتها، وأسلوب إدارتها** — هذه الوثيقة — وتدعم: Frontend Engineering · Backend Engineering · Database Development · API Development · DDD · Automated Testing · Containerized Development · Git & Version Control · DevOps Automation · **AI Engineering لاحقاً**.

## النطاق

المبادئ العشرة والمخطط الرفيع وخط الأساس المقترح (§19) — **تصميم حصراً**: Device Audit NOT PERFORMED · System Modifications NOT AUTHORIZED — ولا تثبيت ولا تمكين ولا تعديل (§23: المحظور اثنا عشر حرفياً).

## التفاصيل التقنية

### المبادئ المعمارية العشرة (§2 حرفياً)

| المبدأ | الوصف الحرفي |
|---|---|
| Developer Productivity | رفع كفاءة المطور |
| Environment Isolation | عزل أدوات وبيئات التطوير |
| Reproducibility | إمكانية إعادة إعداد البيئة |
| Security First | حماية الجهاز والاعتماديات |
| Resource Efficiency | الاستخدام الفعال لموارد الجهاز |
| Portability | دعم الانتقال إلى بيئة أخرى |
| Automation | تقليل المهام اليدوية |
| Maintainability | سهولة الصيانة والتحديث |
| Compatibility | توافق الأدوات مع بعضها |
| Least Privilege | عدم استخدام صلاحيات أعلى من الحاجة |

### المخطط الرفيع المستوى (§3 حرفياً)

```text
DEVELOPER → WINDOWS WORKSTATION
→ [EDITOR: VS Code | TERMINAL: PowerShell | VERSION CONTROL: Git]
→ DEVELOPMENT TOOLCHAIN
→ [FRONTEND: Node.js · pnpm · Next.js · TypeScript | BACKEND: Python · Virtual Environment · Django · DRF]
→ DATABASE TOOLING: PostgreSQL
→ CONTAINER TOOLING: Docker (Optional)
→ QUALITY ENGINEERING: [Lint | Tests | Build] → Git / CI
```

### خط الأساس المقترح (§19 حرفياً — أربعة عشر صفاً)

| الفئة | خط الأساس المقترح | الدليل الفعلي / الحالة |
|---|---|---|
| OS | Windows | السياق الحالي — Device Audit معلق |
| Editor | VS Code | .editorconfig موحد — بلا .vscode منشأة (§7.3 حرفياً) |
| Terminal | PowerShell | سكربتات ×3 قائمة |
| Source Control | Git | REP-010 (init-git.ps1) |
| Frontend Runtime | Node.js | engines ≥20.11 |
| JS Package Manager | pnpm | 9.15.9 packageManager |
| Backend Runtime | Python | ≥3.12 — CI 3.12 |
| Python Environment | Isolated Virtual Environment | python -m venv (setup-dev.ps1 حرفياً) |
| Database Client | PostgreSQL Client | مرشح الاختيار — [WSA-010](database-tooling-specification.md) |
| Containers | Docker Desktop — **Conditional** | Should Have — تقييم [WSA-011](container-tooling-assessment.md) |
| Browser | Chromium-based | مرشح — [WSA-012](browser-api-tooling-specification.md) |
| Automation | PowerShell Scripts | سكربتات ×3 — [WSA-006](powershell-automation-strategy.md) |
| Testing | Frontend & Backend Test Tools | pytest 22 + vitest 22 حية |
| — | **"لا تعتبر الأدوات أو المواصفات الواردة فيها معتمدة أو مثبتة فعلياً"** | FINAL GOVERNANCE STATEMENT حرفياً |

### القاعدة الختامية الحرفية (FINAL GOVERNANCE STATEMENT)

**"هذه الوثيقة مواصفة هندسية مقترحة لمحطة عمل المطور. لا تعتبر الأدوات أو المواصفات الواردة فيها معتمدة أو مثبتة فعلياً. يجب إجراء Device Audit وCompatibility Review والحصول على الموافقات المطلوبة قبل أي تعديل على الجهاز."**

## الاعتماديات

[معمارية بيئة التطوير DEA-001](../development-environment-architecture.md) · [DERS](../requirements/ders-development-environment-requirements.md) (DER-002/003) · سلسلة ADR-11121..11136 ([سجل WSA-017](adr-register.md)).

## معايير القبول

- **AC-01**: توثيق Workstation Architecture — هذه الوثيقة (المبادئ والمخطط وخط الأساس).
- **AC-20**: اعتماد Workstation Baseline — معلق ببوابة §24 ([تقرير الجاهزية WSA-018](workstation-readiness-report.md)).

## المراجع

1. [سجل القرارات WSA-017](adr-register.md) — ADR-11121..11136.
2. [تقرير الجاهزية WSA-018](workstation-readiness-report.md) — بوابة §24.
