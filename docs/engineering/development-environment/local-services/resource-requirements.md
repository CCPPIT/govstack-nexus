# متطلبات الموارد — Resource Requirements

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | متطلبات الموارد (LS-015 — §17) |
| **معرف الوثيقة** | MVB-PH11.1.6-LS-015 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.6 — ضمن 11.1 |

## الغرض

توثيق تقييم استهلاك الموارد (§17) — والحرفية الحاكمة: **"يجب أن تكون البيئة قابلة للتشغيل على جهاز المطور دون استهلاك موارد غير ضروري"** — دون قياس تشغيلي فعلي (البيئة الحية معلقة — Device Audit بWSA-011.2).

## النطاق

جدول الاهتمامات الخمسي §17 — بالحالة والتخفيف.

## التفاصيل التقنية

### 1) جدول الاهتمامات (§17) — الحالة والتخفيف

| Resource | Concern | الحالة الفعلية | التخفيف الموثق |
|---|---|---|---|
| CPU | Background Processing | عامل واحد معلن (nexus-celery) + بلا مهام أعمال — الحمل شبه صفر | Conditional Adoption (§23) — بلا مهام لا استهلاك |
| RAM | Redis and Containers | خمس حاويات معلنة — Redis بذاكرة غير مقيدة (بلا maxmemory بالتكوين) — موثق | Minimal Profile (ADR-1434) + حدود الذاكرة بقرار 11.1.7 |
| Disk | PostgreSQL and Object Storage | حجمان دائمان (nexus_pgdata · nexus_redisdata) — بلا تخزين كائنات | حذف volumes عند إعادة البناء + بلا MinIO |
| Network | Local Service Communication | شبكة compose داخلية + 4 منافذ للمضيف | Local-Only Binding (قرار ADR-1429) يقلل السطح |
| Startup Time | Developer Productivity | depends_on service_healthy قد يطيل الإقلاع قليلاً — مقايضة موثقة بالجاهزية | healthchecks سريعة (5s intervals) |

### 2) الحرفية التطبيقية

الفعلي الخمسي الحاويات (postgres · redis · backend · celery · web) يشغَّل بأمر واحد أو بخدمات مفردة (compose service selection) — والاختبار بلا أي حاويات (:memory: + EAGER — Lightweight حرفياً) — أي خدمة إضافية (Email · MinIO · Monitoring) تخالف "دون استهلاك موارد غير ضروري" قبل حاجتها الموثقة.

### 3) الحدود

لا حدود موارد (limits) بالتكوين القائم — إضافتها تعديل compose (§24) — بقرار 11.1.7 — ولا قياس أداء فعلي الآن (بيئة تشغيل معلقة).

## الاعتماديات

[service-inventory.md](service-inventory.md) · [development-profiles.md](development-profiles.md) — LS-016 · قراري ADR-1432/1434.

## معايير القبول

AC-15 (متطلبات الموارد مقيَّمة) — الخمسي بالحالة والتخفيف.

## المراجع

- [lifecycle-specification.md](lifecycle-specification.md) · [../database/database-readiness-report.md](../database/database-readiness-report.md) — الموارد القاعدية.
