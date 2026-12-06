# استراتيجية النسخ الاحتياطي والاستعادة (Backup & Recovery Strategy)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | استراتيجية النسخ الاحتياطي والاستعادة للمحطة |
| **معرف الوثيقة** | MVB-PH11.1.2-WSA-016 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.2 — ضمن 11.1 (معتمدة ببوابة §22) |

## الغرض

النسخ الاحتياطي والاستعادة (§18): ما يستحق النسخ (خمسة) وما يستبعد أو يحمى (خمسة) والحرفية الفاصلة — Backups Encrypted Backup Strategy (§15 حرفياً).

## النطاق

التصميم — **بلا تنفيذ نسخ أو أدوات** (§23 حرفياً) — والنسخ للكود عبر Git (remote) هو القائم التصميمياً (REP-010).

## التفاصيل التقنية

### ما يستحق النسخ الاحتياطي (§18 حرفياً — خمسة)

| البند | الواقي الفعلي / الحالة |
|---|---|
| Source Code | **Git remote = النسخ الأساسي للكود** (init-git.ps1 بـ-RemoteUrl — REP-010) |
| Local Documentation | docs/ ضمن المستودع — تحميه Git تلقائياً |
| Developer Configuration | إعدادات المطور المحلية (خارج المستودع) — نسخ يدوي مستقبلي بقرار |
| Important Development Data | بيانات التطوير المهمة — تحديد مستقبلي |
| Approved Local Artifacts | المخرجات المعتمدة — حصراً المعتمدة |

### ما يستبعد أو يحمى (§18 حرفياً — خمسة)

| البند | المعالجة |
|---|---|
| Secrets | **لا تُنسخ لأي جهة** — وحتى النسخ المحلي مشفر (§15) |
| Temporary Files | مستبعدة |
| Cache Directories | .turbo · .ruff_cache · __pycache__ — مستبعدة (وMakefile clean ينظفها) |
| Rebuildable Dependencies | node_modules · بيئة .venv — مستبعدة (إعادة بناء بأوامر موثقة: pnpm install + pip install -e ".[dev]") |
| Unnecessary Generated Artifacts | .next ومخرجات البناء — مستبعدة (قابلة لإعادة البناء) |

### الحرفية الفاصلة الحاكمة

**"النسخ الاحتياطي للكود لا يغني عن النسخ الاحتياطي لقواعد البيانات أو خدمات التخزين"** — نسخ قاعدة التطوير المحلية (nexus_pgdata) وتخزين الملفات مستقبلاً = مسؤوليات منفصلة بقراراتها (استراتيجية Backup & Recovery Policy للقاعدة فجوة مسجلة — FR-DB-008/DERS-006).

### قواعد الاستعادة

1. الاستعادة الكاملة = clone + install + .env من قالب + صعود الخدمات — موثقة بخطوات سير العمل (DEA-010) — Reproducibility (§2 حرفياً).
2. النسخ المشفرة حصراً (Encrypted Backup Strategy — §15) — بلا وجهة سحابية الآن (لا حسابات — D-43/D-44).
3. اختبار الاستعادة الدوري مستقبلي بقرار (Backup & Restore Testing — FR-DB-008).

## الاعتماديات

[ADR-11136 استراتيجية النسخ](../../../decisions/ADR-11136-workstation-backup-strategy.md) · [التخزين WSA-014](filesystem-storage-strategy.md) · [DERS-006 FR-DB-008](../requirements/database-requirements.md).

## معايير القبول

- **AC-17**: تحديد Backup Strategy — الخمسة والخمسة والحرفية الفاصلة أعلاه.
- صفر تنفيذ نسخ أو وجهات — التصميم حصراً (§23 حرفياً).

## المراجع

1. [مواصفة المحطة WSA-001](workstation-architecture-specification.md).
2. [REP-010 init-git](../../../architecture/repository/repository-decisions.md) — السجل المركزي.
