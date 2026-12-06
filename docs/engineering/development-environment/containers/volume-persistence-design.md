# تصميم الأحجام والاستمرارية — Volume and Persistence Design

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | تصميم Volumes (CON-007 — الخرج CON-D07 · §8) |
| **معرف الوثيقة** | MVB-PH11.1.7-CON-007 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.7 — ضمن 11.1 |

## الغرض

توثيق استراتيجية التخزين المستمر (§8) — الأنواع الأربعة وقاعدة PostgreSQL الحرجة — بجسد قائم منفذ.

## النطاق

الأنواع الأربعة · استمرارية PostgreSQL · Bind Mounts التطويرية.

## التفاصيل التقنية

### 1) أنواع التخزين (§8.1 — بالحالة)

| Type | Purpose | Persistence | الجسد |
|---|---|---|---|
| Bind Mount | مشاركة ملفات المشروع | مرتبطة بمسار Host | غير مستخدم بالcompose القائم (تقييم §8.3) |
| Named Volume | حفظ بيانات الخدمات | مستقلة عن عمر Container | **منفذ** — nexus_pgdata · nexus_redisdata |
| Anonymous Volume | تخزين مؤقت أو تلقائي | أقل وضوحاً في الإدارة | غير مستخدم |
| Temporary Filesystem | ملفات مؤقتة | تزول مع الحاوية | غير مستخدم |

### 2) استمرارية PostgreSQL (§8.2) — القاعدة الحرجة

**"عند تشغيل PostgreSQL داخل Container يجب استخدام Named Volume مخصص للبيانات"** — **"يجب ألا يعتمد استمرار بيانات قاعدة البيانات على عمر Container"** — **Critical Rule: حذف Container لا ينبغي أن يؤدي تلقائياً إلى حذف بيانات PostgreSQL** — **"كما يجب أن تكون عمليات حذف Volumes محمية بإجراءات مراجعة ونسخ احتياطي"** — والجسد: nexus_pgdata named volume منفذ (mount + تعريف — عدّان آلي) — والحماية المرجعية: سياسات النسخ والاستعادة DBE-012/013 (pg_dump/pg_restore) — والتحذير الحرفي §18: لا `docker compose down -v` دون مراجعة.

### 3) Bind Mounts التطويرية (§8.3) — التقييم الخماسي

يمكن تقييم Bind Mount لمشاركة ملفات Frontend وBackend أثناء التطوير مع مراعاة: **Windows Filesystem Performance** · **WSL2 Filesystem Behavior** · **File Watching Reliability** (Next.js وDjango Reload — CON-012) · **Node.js Dependency Directories** (node_modules معزول — مستثنى .dockerignore حرفياً) · **Python Virtual Environment Isolation** (.venv معزول) — **بلا تفعيل الآن** (§23: لا تعديل compose) — والقرار بقياس فعلي (Windows vs WSL2 — ADR-11173/11179).

### 4) الاستراتيجية المستهدفة

Named Volumes حصراً للبيانات الدائمة (القائم نمطاً) · Bind Mounts للتطوير عند اعتمادها بالقياس · لا Anonymous Volumes · حذف الحجم مراجعة+نسخة — وحذف أي Volume عملية صريحة موثقة (§17 التمييز الخماسي).

## الاعتماديات

[network-design.md](network-design.md) · [../database/backup-policy.md](../database/backup-policy.md) — DBE-012 · [../database/restore-policy.md](../database/restore-policy.md) — DBE-013 · قرار ADR-11179.

## معايير القبول

AC-08 (توثيق Persistent Volumes) — الأنواع الأربعة والقاعدة الحرجة والحماية.

## المراجع

- [compose-design.md](compose-design.md) — CON-003 · [../local-services/lifecycle-specification.md](../local-services/lifecycle-specification.md) — LS-011.
