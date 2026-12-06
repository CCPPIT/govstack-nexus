# معمارية بيئة التطوير (Development Environment Architecture)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | معمارية بيئة التطوير |
| **معرف الوثيقة** | MVB-PH11.1-DEA-001 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §22) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1 — ضمن MVB-PH11 (الأب معتمد ببوابة §26) |

## الغرض

الهدف الحرفي §1: **"تحديد البنية الهندسية التي تسمح للمطورين ببناء وتشغيل واختبار مكونات المنصة"** بطريقة بصفات ثماني: **Consistent · Reproducible · Secure · Maintainable · Scalable · Developer-Friendly · Environment-Isolated · Automation-Ready** — **والمرحلة لا تنفذ هذه المكونات وإنما تحدد معمارية تشغيلها وتكاملها** (حرفياً §1).

## النطاق

بيئة التطوير قادرة على دعم (§1 حرفياً — بصيغة المقترح غير المعتمد): Next.js Frontend · Django Backend · PostgreSQL Database · API Integration · DDD Architecture · Automated Testing · Docker-Based Development · Continuous Integration · Future CI/CD · **Future AI Engineering Components** — وكل مكوّن من هذه القائمة يبقى مقترحاً حتى مراجعة التوافق والموافقة الصريحة (FINAL GOVERNANCE RULE).

## التفاصيل التقنية

### المبادئ المعمارية العشرة (§2 حرفياً)

| المبدأ | الوصف الحرفي |
|---|---|
| Reproducibility | إمكانية إعادة إنشاء البيئة بنفس الإعدادات |
| Separation of Concerns | فصل مسؤوليات الأدوات والخدمات |
| Environment Isolation | عزل بيئات التطوير والاختبار والإنتاج |
| Least Privilege | منح أقل صلاحيات لازمة |
| Configuration as Code | توثيق الإعدادات وإدارتها بصورة قابلة للمراجعة |
| Dependency Isolation | فصل اعتماديات Frontend وBackend |
| Automation First | أتمتة الفحوصات والمهام المتكررة |
| Observability | إمكانية تتبع الأخطاء وحالة الخدمات |
| Portability | دعم الانتقال بين بيئات التشغيل |
| Simplicity First | عدم إدخال أدوات لا توجد حاجة حقيقية إليها |

### جدول المكدس المقترح (§3.1 — عشرون طبقة)

| الطبقة | التقنية المقترحة | المسؤولية |
|---|---|---|
| Operating System | Windows | Developer Workstation |
| Code Editor | Visual Studio Code | تحرير الكود |
| Development Terminal | PowerShell | Commands & Automation |
| Version Control | Git | Source Control |
| Frontend Runtime | Node.js | JavaScript Runtime |
| Frontend Package Manager | pnpm | Dependency Management |
| Monorepo Orchestration | Turborepo | Workspace Tasks |
| Frontend | Next.js + React | Web Application |
| Language | TypeScript | Type Safety |
| Backend Runtime | Python | Backend Execution |
| Backend Framework | Django | Application Foundation |
| API Framework | Django REST Framework | REST APIs |
| Python Package Manager | uv / Poetry | Pending Decision |
| Database | PostgreSQL | Relational Persistence |
| Containerization | Docker | Environment Isolation |
| Local Orchestration | Docker Compose | Local Service Coordination |
| API Contract | OpenAPI | API Documentation |
| Frontend Testing | Vitest / Playwright | Testing |
| Backend Testing | pytest | Testing |
| CI | GitHub Actions | Candidate — Automated Validation |

**الملاحظة الهندسية الحرفية §3:** "اختيار الأدوات نهائياً يتطلب مراجعة التوافق والإصدارات المدعومة وتكلفة التشغيل والصيانة. **الجدول لا يمثل اعتماداً نهائياً**." — مواضع التعليق الصريح: مدير Python بوضع **Pending Decision** (§3) · منصة CI بوضع **Candidate** (§3) · Playwright مرشح غير مثبت (vitest هو القائم الفعلي بالحزم الثلاث المختبرة) · أداة توليد OpenAPI غير مثبتة (العقد النصي packages/api-contracts/openapi/api-v1.yaml قائم من سابقة).

### المخطط الرفيع المستوى (§4.1 حرفياً)

```text
DEVELOPER → WINDOWS WORKSTATION → [VISUAL STUDIO CODE | POWERSHELL]
→ GIT REPOSITORY → GOVSTACK NEXUS MONOREPO
→ [FRONTEND WORKSPACE (Next.js + React / TypeScript) | BACKEND WORKSPACE (Django + DRF / Python)]
→ OPENAPI CONTRACTS → POSTGRESQL → LOCAL DEVELOPMENT SERVICES
→ AUTOMATED TESTING → QUALITY VALIDATION → CONTINUOUS INTEGRATION
```

### تفسير المعمارية (§4.2 — تسعة بنود حرفياً)

**Workstation**: جهاز المطور وأدواته · **Repository**: المصدر الموحد للمشروع · **Frontend Workspace**: واجهة المستخدم · **Backend Workspace**: منطق الأعمال والخدمات · **API Contracts**: الاتفاقيات بين الواجهة والخلفية · **PostgreSQL**: التخزين العلائقي · **Local Development Services**: الخدمات المحلية اللازمة للتطوير · **Automated Testing**: اختبارات المكونات والتكامل · **CI**: التحقق من التغييرات قبل دمجها.

### الأدلة الفعلية من المستودع (Repository Inspection)

pnpm-workspace.yaml (مساكن apps/* + packages/* — قرارا REP-001/REP-005 الموثقان) · turbo.json (مهام build/dev/typecheck/test/lint/format:check بذاكرة Turborepo) · **Makefile (الخرج ROOT-011 — واجهة الأوامر الموحدة مع ملاحظة Windows الإلزامية: GNU Make غير مثبت افتراضياً والبديل الرسمي scripts/development/dev-commands.ps1)** · .env.example بقواعده · pnpm-lock.yaml (2946 سطراً) — البيئة الفعلية **أدغن من المكدس المفترض** وتقارن صفاً-بصف في [مصفوفة التوافق](../devops/toolchain-compatibility-matrix.md).

### الحوكمة التوثيقية (مرساة ADR-11115)

التوثيق ثلاثي الطبقات: **README** (الأوامر الحية) · **docs/engineering/** (المواصفات) · **docs/decisions/** (القرارات) — وأداة بلا توثيق ثلاثي ليست جزءاً من البيئة — وفق القاعدة الختامية الحرفية: **"لا تعتبر أي تقنية أو أداة أو خدمة أو إعداد معتمداً لمجرد ظهوره في هذه الوثيقة"** (FINAL GOVERNANCE RULE).

## الاعتماديات

[DEV-DEL-001 أساس DevOps](../devops/development-environment-architecture.md) (معتمد ببوابة §26) · [مصفوفة التوافق DEV-003](../devops/toolchain-compatibility-matrix.md) · سجلات BIR-001..020 (docs/architecture/backend-integration/) · [ADR-1101 استراتيجية البيئة](../../decisions/ADR-1101-development-environment-strategy.md) · سلسلة ADR-11101..11115 (docs/decisions/).

## معايير القبول

- **AC-01**: توثيق Development Environment Architecture — هذه الوثيقة (مبادئ §2 + مكدس §3.1 + مخطط §4.1).
- **AC-16**: اعتماد القرارات الأساسية قبل التنفيذ — كل قرار بالسلسلة **Proposed (بوابة §22)** — **"يجب أن يسبق التنفيذ فحص المستودع ومراجعة التوافق والموافقة الصريحة على التغييرات"** (FINAL GOVERNANCE RULE حرفياً).

## المراجع

1. [وثيقة DevOps الشقيقة](../devops/development-environment-architecture.md) — DEV-DEL-001.
2. [سجل القرارات المركزي](../../architecture/repository/repository-decisions.md) — C-30/D-43 وC-31/D-44.
3. سلسلة قرارات هذه المرحلة: ADR-11101..11115 في [docs/decisions/](../../decisions/README.md).
