# استراتيجية اختبار الأمن والتحقق — Security Testing Strategy

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | استراتيجية الاختبارات الأمنية (D-111801 — §1..§3 و§11 و§28..§31) |
| **معرف الوثيقة** | MVB-PH11.1.18-D-111801 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.18 — ضمن 11.1 |

## الغرض

بناء Security Assurance Process يثبت أن المتطلبات الأمنية مصممة بصورة صحيحة وأن تنفيذها قابل للتحقق (§1) — والحرفيات الحاكمة: **"لا يكفي وجود ضابط أمني في الوثائق؛ يجب تحديد طريقة اختبار فعاليته"** (§3.4) و**"يجب أن تكون الاختبارات محكومة بالنطاق والتصريح، خصوصاً عند التعامل مع أنظمة حكومية أو خارجية"** (§3.6) — والقاعدة الحاكمة المطلقة: **"A security control is not proven secure merely because it exists in an architecture document."** — والقاعدة الختامية: **"Design the defense. Model the threats. Test the controls. Verify the evidence. Manage the residual risk."** — والحرفية الختامية: **"لا تعتبر المرحلة مكتملة بمجرد إعداد المستندات"** (§37)

## النطاق

الأهداف SVA-001..012 · المبادئ الستة · الأنواع الاثنا عشرية · الأتمتة والملفات · المقاييس.

## التفاصيل التقنية

### 1) الأهداف والمبادئ (§2 و§3 — SVA-001..012)

Threat Identification · Attack Surface Discovery · Risk Assessment · Security Testing · Vulnerability Discovery · API Security Assurance · Identity Security Validation · Infrastructure Validation · Supply Chain Validation · Security Regression · Risk-Based Remediation · Security Evidence — والمبادئ: Security Testing by Design (**"يجب تصميم الاختبارات الأمنية أثناء تصميم النظام، وليس بعد اكتمال التطوير فقط"**) · Risk-Based Testing · Continuous Validation · Defense Validation · Reproducibility · Safe Testing.

### 2) أنواع الاختبارات (§11 — الاثنا عشرية) والأتمتة (§28)

SAST · DAST · SCA · IAST · API Security Testing · Container Scanning · IaC Scanning · Secrets Scanning · Configuration Testing · Penetration Testing · Fuzz Testing · Security Regression — وملف الـPipeline (Developer Commit → Secret Scanning → Static Analysis → Dependency Scanning → Unit Security Tests → API Contract Checks → Container/IaC Scanning → Build Validation → Security Gates → Approved Deployment) والبروفايلات الستة (Developer · Pull Request · Main · Scheduled · Release · Staging) وسياسة البوابة الخمسية (§28.3 — **"يجب تحديد قواعد الاستثناءات وصلاحية قبول المخاطر بصورة رسمية"**) — **والجسد الحي**: **صفر أدوات أمنية مثبتة** (لا semgrep ولا bandit ولا zap — فحص آلي — §36 حرفياً: "تثبيت أدوات أمنية" و"تعديل ملفات CI/CD" خارج النطاق) وci.yml الوحيد الحي بلا security workflow — **وruff الحي فعلاً** (المرشح الوحيد المثبت ب§12.3 — يعمل بالفحص المستمر — بطارية 46) وpytest الحي 22 passed (Unit Security Tests نمطاً — سلاسل الرفض السلفية D-111209).

### 3) السيناريوهات والمقاييس والهيكل (§31 و§29 و§30)

السيناريوهات ST-001..015 (Provider accesses another provider's product → Denied · Expired token → Rejected · Invalid webhook signature → Rejected · Sensitive information appears in logs → Security finding created ...) ، والقائمة الكاملة: ST-001 (Provider attempts to access another Provider's product → Access denied) · ST-002 (Unauthorized access to Compliance Evidence → Denied) · ST-003 (Expired authentication token → Request rejected) · ST-004 (Invalid webhook signature → Rejected) · ST-005 (Cross-tenant data access → Blocked) · ST-006 (Sensitive information appears in logs → Security finding created) · ST-007 (Public access to private evidence file → Denied) · ST-008 (Oversized upload request → Controlled rejection) · ST-009 (Privilege escalation attempt → Denied and logged) · ST-010 (Secret committed to repository → Pipeline blocked and finding created) · ST-011 (Insecure dependency with known CVE → SCA finding created) · ST-012 (Insecure IaC configuration detected → Deployment gate triggered) · ST-013 (Malformed webhook payload → Rejected safely) · ST-014 (Sensitive data exposed in error response → Security finding created) · ST-015 (Fixed vulnerability resurfaces → Regression test fails) — **"هذه سيناريوهات اختبار مقترحة، وليست نتائج اختبار فعلية"** — والمقاييس العشرية (§29 — Threat Coverage · Attack Surface Coverage · Vulnerability Aging · False Positive Rate ...) — **"لا توضع أهداف رقمية نهائية قبل وجود Baseline وقياس فعلي"** — — **وبوابات §37 الثمانية**: Gate 1 Scope Approval · Gate 2 Threat Modeling Review · Gate 3 Test Strategy Approval · Gate 4 Test Environment Readiness · Gate 5 Security Testing Execution · Gate 6 Findings Review · Gate 7 Remediation and Retesting · Gate 8 Final Security Validation — **والهيكل المقترح: "هذا الهيكل مقترح للتوثيق والتنظيم، ولا يعني إنشاء الملفات أو تشغيل الأدوات"** — **والجسد الدقيق**: docs/security-testing/ ×26 منشأة بالتوثيق (بلا security/ بالجذر — فحص آلي — القرار الموثق: docs/security/testing/ لم تُنشأ حفاظاً على فحص السلف FROZEN-11 — docs/security تبقى ×25 مباشرة — §30 تصوري حرفياً).

## الاعتماديات

[../security/infrastructure-security-architecture.md](../security/infrastructure-security-architecture.md) — D-111701 سلفاً · [../engineering/development-environment/testing/security-testing-strategy.md](../engineering/development-environment/testing/security-testing-strategy.md) — D-111209 السلف · قرار ADR-111805.

## معايير القبول

AC-01 (توثيق Security Testing Strategy) — هذه الوثيقة · SVA-001..012 بالجدول.

## المراجع

- [../security/validation-plan.md](../security/validation-plan.md) — D-111723 · [../../.github/workflows/ci.yml](../../.github/workflows/ci.yml) — الحي المجمد · قرار ADR-111805.
