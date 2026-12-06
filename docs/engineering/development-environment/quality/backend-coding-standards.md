# معايير كود الخلفية — Backend Coding Standards

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | معايير الخلفية (CQ-003 — الخرج D-111103 · §5.1 و§7.4) |
| **معرف الوثيقة** | MVB-PH11.1.11-CQ-003 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §22) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.11 — ضمن 11.1 |

## الغرض

توثيق معايير كود Django/DRF (§5.1 العام و§7.4 الخاص) — بالحرفية الحاكمة: **"هذه البنود تحتاج مزيجاً من Static Analysis وCode Review وAutomated Tests؛ لا يمكن ضمانها جميعاً باستخدام Linter واحد"** — بجرد فعلي.

## النطاق

المعايير العامة · بنود Django الاثنا عشر · التوزيع على الأدوات.

## التفاصيل التقنية

### 1) المعايير العامة (§5.1) بالجسد الخلفي

التعليق العربي الإلزامي لكل سطر (Explicit/Readability — معلن بإعداد line-length = 160 نفسه: "واسع لاستيعاب التعليقات العربية الإلزامية لكل سطر") · DDD بالوحدات 45 (Separation) · فاحصا layers/module-graph (الحلقات والاتجاه) · pytest الحي (Testability) · ruff select E/F/I/N/W (Consistency).

### 2) بنود Django الخاصة (§7.4 — الاثنا عشر) وتوزيعها

| البند | أداة الضمان | الجسد |
|---|---|---|
| عدم وضع Business Logic داخل Views | Static + Review (الفاحص الطبقي) | بنية DDD القائمة — views رقيقة بmodules |
| عدم وضع منطق معقد داخل Models | Static + Review | persistence/ رقيقة — Domain entities مستقلة |
| مراجعة QuerySet Efficiency | Review + Tests | لا أوامر DB بالوحدات (فاحص layers) |
| اكتشاف N+1 Query Risks | Review + Static | بنود مستقبلية — بقرار أداة |
| استخدام Transactions عند الحاجة | Review | patterns/ سلفية |
| التحقق من Permissions | Review + Tests | access-control سلفي (DBE) |
| التحقق من Authentication Boundaries | Review + Tests | IAM معزول (فاحص الطبقات) |
| مراجعة Serializers Validation | Static + Review | contracts الـDRF بapi/ |
| التحقق من Migration Safety | Static + Review | ترحيل واحد مجمد + فاحص الأرقام |
| مراجعة Signals للآثار الجانبية | Review | بلا signals حالياً (جرد 45) |
| منع الوصول غير المصرح لبيانات المؤسسات | Tests + Review | عزل المؤسسات (DBE-014) |
| مراجعة Multi-Tenancy Boundaries | Review | سلسلة DBE السلفية |

— والحرفية الحاكمة: **"هذه البنود تحتاج مزيجاً من Static Analysis وCode Review وAutomated Tests؛ لا يمكن ضمانها جميعاً باستخدام Linter واحد"** — قيد دائم على أي ادعاء أتمتة شاملة.

### 3) التوزيع النهائي

Static Analysis (ruff القائم + أداة النوع بقرار ADR-111106 + SAST بقرار ADR-111107) · Automated Tests (pytest الحي + Architecture Tests منفذة) · Code Review (CR-001..010 — CQ-009) — المزيج الثلاثي هو الضمانة لا الأداة الواحدة.

## الاعتماديات

[static-analysis-strategy.md](static-analysis-strategy.md) — CQ-004 · [code-review-policy.md](code-review-policy.md) — CQ-009 · [../backend/backend-structure-specification.md](../backend/backend-structure-specification.md) — BE-002.

## معايير القبول

AC-03 (تحديد معايير Backend) — الاثنا عشر بالتوزيع والحرفية.

## المراجع

- [../backend/ddd-compatibility-specification.md](../backend/ddd-compatibility-specification.md) — DDD السلفي · [phase-readiness-report.md](phase-readiness-report.md) — CQ-014.
