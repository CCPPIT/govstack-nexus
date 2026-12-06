# تصميم الإيقاف الآمن والتنظيف — Safe Shutdown and Cleanup Design

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | الإيقاف والتنظيف (LDW-010 — الخرج LDW-D10 · §14) |
| **معرف الوثيقة** | MVB-PH11.1.8-LDW-010 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §25) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.8 — ضمن 11.1 |

## الغرض

توثيق سير الإيقاف الآمن (§14.1) وفئات التنظيف (§14.2) — بالقاعدتين الحاكمتين: **"Named Volumes: Preserve by Default"** و**"Database Data: Never Automatically Delete"** — بجسد تنظيف قائم آمن.

## النطاق

التسلسل السباعي · الفئات التسع · الجسد.

## التفاصيل التقنية

### 1) سير الإيقاف (§14.1 — السباعي حرفياً)

Shutdown Request → Check Running Services → Stop Application Processes → Stop Background Workers → Stop Containers if Applicable → Verify Shutdown → **Preserve Persistent Data** — والجسد: Makefile docker-down (`docker compose down` — بلا -v حرفياً) وdev-up العكسي المنطقي — والتمييز الخماسي (§17 سلفاً: Stop/Remove Container/Image/Volume/Network) معياراً.

### 2) فئات التنظيف (§14.2 — التسع بالحالة الحرفية)

| Category | Action | الجسد |
|---|---|---|
| Temporary Files | May Be Removed After Review | مغطاة بclean القائم |
| Build Cache | Conditional Cleanup | .turbo/.next/tsbuildinfo — clean حرفياً |
| Node Modules | Reinstallable but Costly | غير محذوفة بclean (Costly حرفياً) |
| Python Cache | Usually Re-creatable | __pycache__ — clean حرفياً |
| Container Images | Remove Only When Appropriate | بلا صور مبنية (§23 سابقة) |
| Containers | Remove After Verification | docker-down بعد التحقق |
| **Named Volumes** | **Preserve by Default** | nexus_pgdata/nexus_redisdata — بلا حذف |
| **Database Data** | **Never Automatically Delete** | القاعدة المطلقة |

### 3) الجسد الآمن القائم

Makefile clean الحرفي: **"تنظيف مخرجات البناء والذاكرة المؤقتة (لا يمس الملفات المصدرية أبداً)"** — أهدافه (.turbo · apps/web/.next · tsconfig.tsbuildinfo · coverage · __pycache__) ضمن Temporary/Build Cache حصراً — وdocker-down بلا -v (الموافق لحماية Volumes) — و dev-up/up دمج قد يخالف التدرج — والإيقاف الموحد (dev:stop) بقرار ADR-11193.

### 4) الاستراتيجية المستهدفة

dev:stop (إيقاف تدريجي موثق) وdev:clean (التنظيف المصنف — Destructive المستويات العليا بموافقة صريحة) توثيق بقرار — والقاعدة المطلقة (Database Data) قيد دائم يتجاوز أي أتمتة.

## الاعتماديات

[error-recovery-specification.md](error-recovery-specification.md) — LDW-009 · [../containers/volume-persistence-design.md](../containers/volume-persistence-design.md) — CON-007 (الحماية) · [../../../../Makefile](../../../../Makefile) — clean/docker-down · قرار ADR-11193.

## معايير القبول

AC-11 (توثيق Safe Shutdown) — السباعي · AC-12 (حماية Persistent Data) — القاعدتان الحرفيتان والجسد.

## المراجع

- [../local-services/lifecycle-specification.md](../local-services/lifecycle-specification.md) — LS-011 · [../../../architecture/repository/repository-decisions.md](../../../architecture/repository/repository-decisions.md) — D-50/D-51.
