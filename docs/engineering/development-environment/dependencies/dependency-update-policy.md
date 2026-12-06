# سياسة تحديث الاعتماديات — Dependency Update Policy

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | سياسة التحديث (DEP-012 — الخرج DEP-D12 · §14) |
| **معرف الوثيقة** | MVB-PH11.1.10-DEP-012 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §27) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.10 — ضمن 11.1 |

## الغرض

توثيق إدارة تحديثات المكتبات (§14) — **"يجب ألا تحدث تحديثات المكتبات بصورة عشوائية"** — الفئات السبع والدورة التساعية والقواعد الثمانية — بجرد فعلي للحالة.

## النطاق

الفئات · الدورة · القواعد · الحالة.

## التفاصيل التقنية

### 1) فئات التحديث (§14.1 — السبعة)

Patch (Review and Automated Testing) · Minor (Compatibility Review) · Major (Architecture and Migration Review) · Security Update (Priority Assessment) · Deprecated Package (Replacement Planning) · Abandoned Package (Risk Review) — والجسد يطبق النمط سلفاً: Django/DRF نطاقات ضيقة (Controlled) وpytest حي الاختبار (Automated Testing).

### 2) دورة التحديث (§14.2 — التسعة)

Update Available → Dependency Review → Compatibility Assessment → Create Update Change → Update Lockfile → Run Tests → Security and License Review → Code Review → Merge Approval — والاختبار الحي (22 passed) نمط مرحلة Run Tests — ومراجعة الأمن والترخيص مراحل صريحة قبل الدمج.

### 3) القواعد الثمانية (§14.3)

| القاعدة | الحالة |
|---|---|
| مراجعة التحديثات دورياً | بقرار — لا أدوات بعد (§26) |
| الأولوية للتحديثات الأمنية | قاعدة دائمة |
| عدم تحديث الجميع دفعة واحدة دون مبرر | قاعدة §8.2 (7) الموازية |
| اختبار Major Updates مستقلة | قاعدة Controlled Updates |
| مراجعة Breaking Changes | قاعدة Major (Architecture Review) |
| توثيق التحديثات الجوهرية | قاعدة التوثيق (ADR) |
| توفير Rollback Strategy | منفذ — git + القفل السابق |
| عدم تجاهل الحزم المتوقفة عن الصيانة | قاعدة §15 (الصحة) |

### 4) الحالة الحالية (§26)

**صفر تحديثات مسموحة الآن** — تحديث Dependencies وإنشاء Lockfiles محظورة (Dependency Installation: NOT AUTHORIZED · Lockfile Changes: NOT AUTHORIZED) — والقفل مجمد (2946 سطراً) — وأتمتة التحديثات (Dependabot/Renovate) **بقرار ADR-11222** بعد البوابة (§26 حصراً).

## الاعتماديات

[dependency-versioning-policy.md](dependency-versioning-policy.md) — DEP-005 · [vulnerability-scanning-strategy.md](vulnerability-scanning-strategy.md) — DEP-009 · [dependency-health-assessment.md](dependency-health-assessment.md) — DEP-013 · قرار ADR-11222.

## معايير القبول

AC-11 (تحديد Dependency Update Workflow) — السبعة والتساعية والثمانية.

## المراجع

- [../backend/dependency-management-specification.md](../backend/dependency-management-specification.md) — BE السلفي · [dependency-readiness-report.md](dependency-readiness-report.md) — Breaking Updates (High).
