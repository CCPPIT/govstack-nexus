# معايير كود الواجهة — Frontend Coding Standards

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | معايير الواجهة (CQ-002 — الخرج D-111102 · §5 و§6.5 و§13.1) |
| **معرف الوثيقة** | MVB-PH11.1.11-CQ-002 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §22) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.11 — ضمن 11.1 |

## الغرض

توثيق معايير الكود العامة والمعمارية والواجهية (§5 · §6.5 · §13.1) — بالحرفيات: **"هذه قواعد معمارية مقترحة، ويجب التحقق من ملاءمتها مع التصميم المعتمد قبل تحويلها إلى فحوصات آلية"** و**"الأسماء التالية أمثلة تخطيطية فقط، وليست أوامر مؤكداً وجودها في المشروع"** — بجرد فعلي.

## النطاق

المعايير العامة الاثنا عشر · القواعد المعمارية · حوكمة الاستيراد · الأوامر.

## التفاصيل التقنية

### 1) المعايير العامة (§5.1 — الاثنا عشر)

Readability (الكود واضح وسهل الفهم) · Consistency (أسلوب موحد) · Separation of Concerns · Single Responsibility · DRY (تجنب التكرار غير الضروري) · KISS (تجنب التعقيد غير المبرر) · Explicit over Implicit (تفضيل السلوك الواضح) · Fail Fast (اكتشاف الأخطاء مبكراً) · Defensive Programming (الحالات غير المتوقعة) · Secure by Design (الأمان منذ التصميم) · Testability (سهولة الاختبار) · Maintainability (تسهيل التعديل) — والجسد يطبقها: تعليق عربي إلزامي لكل سطر (Explicit) · بنية FSD للواجهة (Separation) · فاحص module-graph (Fail Fast معماري).

### 2) القواعد المعمارية (§5.2 — بالحرفية) والجسد المنفذ

Domain Layer لا يعتمد Django أو HTTP أو أدوات التخزين · Application Layer ينظم Use Cases · Infrastructure Layer تفاصيل التنفيذ والتكامل · Presentation Layer واجهات API · **الاعتماديات تسير باتجاه Domain Core** · منع Circular Dependencies · عدم وضع Business Logic داخل API Views أو Serializers · عدم تجاوز حدود Bounded Contexts دون عقود — والحرفية: **"هذه قواعد معمارية مقترحة، ويجب التحقق من ملاءمتها مع التصميم المعتمد قبل تحويلها إلى فحوصات آلية"** — والجسد المنفذ فعلاً: فاحصا layers وmodule-graph يفرضان الاتجاه والحلقات آلياً (خمس طبقات و44 وحدة) + حزمة الاختبار (test_layer_boundaries · test_module_graph) — نمط QG-09 حي.

### 3) حوكمة استيراد الواجهة (§6.5 — الستة)

منع Circular Imports (الفاحص المعماري) · Import Aliases واضحة (@nexus/* وapps/web paths) · فصل Internal عن External (tseslint consistent-type-imports القائم) · تجنب Deep Imports غير المصرح (Public API للحزم — DEP-014 سلفاً) · الالتزام بحدود Feature Modules (بنية FSD) · تجنب استيراد تفاصيل Infrastructure داخل Domain-oriented UI logic (الحدود الطبقية).

### 4) أوامر التطوير (§13.1 — بالحرفية)

**"الأسماء التالية أمثلة تخطيطية فقط، وليست أوامر مؤكداً وجودها في المشروع"** — والأمثلة (pnpm lint · format:check · typecheck · test · ruff check · ruff format --check · pytest) — والجسد الفعلي أصدق من الأمثلة: الأوامر القائمة بسكربتات الجذر (lint · format:check · typecheck · test عبر turbo — والثلاثة الأولى منفذة بالCI) وbackend (ruff check · ruff format --check منفذان بالCI) — والحرفية: **"يجب تعريف أوامر موحدة بعد مراجعة بنية المستودع والـ Package Scripts الفعلية"** — منفذة (المراجعة هذه) — والتحديث بقرار (§20).

## الاعتماديات

[static-analysis-strategy.md](static-analysis-strategy.md) — CQ-004 · [../dependencies/internal-package-governance.md](../dependencies/internal-package-governance.md) — DEP-014 · [../architecture/repository/repository-decisions.md](../../../architecture/repository/repository-decisions.md) — REP.

## معايير القبول

AC-02 (تحديد معايير Frontend) — الاثنا عشر والمعمارية والاستيراد بالحرفيات.

## المراجع

- [../frontend/workspace-structure.md](../frontend/workspace-structure.md) — FE-001 · [tool-evaluation-report.md](tool-evaluation-report.md) — CQ-011.
