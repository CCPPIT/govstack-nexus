# سياسة تسمية قواعد البيانات — Database Naming Convention

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | سياسة التسمية (DBE-006 — §8) |
| **معرف الوثيقة** | MVB-PH11.1.5-DBE-006 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.5 — ضمن 11.1 |

## الغرض

توثيق سياسة التسمية الموحدة (§8) — **"هذه أسماء مقترحة وليست موارد تم إنشاؤها"** (حرفياً) — دون إنشاء Users أو Roles (§25).

## النطاق

الأمثلة التوضيحية الست + القواعد الست — بجرد فعلي للأسماء القائمة.

## التفاصيل التقنية

### 1) الأمثلة التوضيحية (§8) مقابل القائم

| Resource | المثال التوضيحي | القائم الفعلي |
|---|---|---|
| Development Database | govstack_nexus_dev | **govstack_nexus** (POSTGRES_DB بcompose وdevelopment.py — التعليق: "اسم القاعدة (افتراضي للتطوير)") |
| Testing Database | govstack_nexus_test | بلا قاعدة — SQLite :memory: (بلا اسم مورد أصلاً) |
| Staging Database | govstack_nexus_staging | غير منشأة (معلنة) |
| Application Role | govstack_app | **nexus_dev** (POSTGRES_USER — دور التطبيق الوحيد القائم) |
| Migration Role | govstack_migrator | غير منشأ (معلن بقرار ADR-1386) |
| Read-Only Role | govstack_readonly | غير منشأ (معلن بقرار ADR-1386) |

قرار المواءمة النهائي (إبقاء govstack_nexus/nexus_dev أو التبني الحرفي للأمثلة) بقرار ADR-1385 عند إنشاء البيئات — المبادئ القائمة لا تُخترق.

### 2) القواعد الست (§8) — حالة كل قاعدة

1. أسماء واضحة → govstack_nexus · nexus_dev واضحان **ملتزم** · 2. استخدام lowercase → القائمة كلها lowercase **ملتزم** · 3. استخدام snake_case → govstack_nexus · nexus_pgdata **ملتزم** · 4. تجنب الأسماء العامة → بادئة nexus_* · govstack_* **ملتزم** · 5. فصل Application Identity عن Human Identity → nexus_dev دور تطبيق؛ الأدوار البشرية مستقبلية بقرار **مكمل بقرار** · 6. عدم مشاركة صلاحيات جميع البيئات → قوالب بيئات منفصلة + إلزامية الإنتاج **ملتزم**.

### 3) الحدود

لا إنشاء قواعد أو أدوار بالأسماء المقترحة (§25) · لا تعديل POSTGRES_DB/USER القائمة (§25) — السياسة تصميم مستقبلي.

## الاعتماديات

[environment-isolation-specification.md](environment-isolation-specification.md) · [access-control-specification.md](access-control-specification.md) · قرار ADR-1385 (Proposed).

## معايير القبول

AC-07 (سياسة التسمية موثقة) — الأمثلة والقواعد الست بالمواءمة الفعلية.

## المراجع

- [../database-environment-specification.md](../database-environment-specification.md) — الأم · [database-readiness-report.md](database-readiness-report.md) — DBE-020.
