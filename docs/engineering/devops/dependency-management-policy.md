# سياسة إدارة الاعتماديات (Dependency Management Policy)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | سياسة إدارة الاعتماديات — Frontend وBackend |
| **معرف الوثيقة** | MVB-PH11-DEV-006 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §26) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11 |

## الغرض

إدارة اعتماديات بالسياسة الموحدة — Frontend بpnpm وBackend ببايثون **مستقلاً** — **"لا نخلط إدارة حزم Python مع إدارة حزم JavaScript/TypeScript"** (حرفياً §7).

## النطاق

**Frontend الستة حرفياً §7:** Lockfile Governance · Dependency Version Pinning · Workspace Dependency Rules · Dependency Updates · Vulnerability Scanning · License Review · Removal of Unused Dependencies — **Backend الستة حرفياً §7:** Python Project Metadata · Lockfile Strategy · Development Dependencies · Production Dependencies · Reproducible Installation · Dependency Security Review.

## التفاصيل التقنية

**الأدلة الفعلية (فحص فعلي):** pnpm-lock.yaml (2946 سطراً) و`--frozen-lockfile` إلزامياً بCI ("REP-006 قاعدة 6" حرفياً ci.yml) وpackageManager مثبت-صراحة — وبالواجهة البايثونية: pyproject.toml بكتلتين (dependencies إنتاجية ستة · optional-dependencies dev ثلاثة: pytest/pytest-django/ruff حصراً) وCI يثبت `pip install ".[dev]"` (تثبيت قابل-للإعادة من القيود) — **الفجوات المسجلة (D-43)**: Lockfile Strategy للبايثون تنتظر اعتماد المدير (uv أو Poetry — "Pending Decision" حرفياً §3) · Vulnerability Scanning وLicense Review وSBOM تقييمات تصميمية ([DEV-016](build-artifact-strategy.md)) تفعّل بأدوات معتمدة لا تثبيتها الآن — **حدود الحزم**: فاحص حدود المستودع (14 فحصاً) يمنع العبور والدوران بين الحزم.

## الاعتماديات

[DEV-003](toolchain-compatibility-matrix.md) · [ci.yml](../../../.github/workflows/ci.yml) — التثبيت الموثق · [ADR-1105](../../decisions/ADR-1105-python-dependency-manager.md) · D-43.

## معايير القبول

- AC-05: استراتيجية إدارة الاعتماديات معتمدة (الاثنتا عشرة + فصل الحزم الحرفي + الفجوات المسجلة).
- الحالة: Proposed — Pending Approval (بوابة §26).

## المراجع

MVB-PH11 §7 · pnpm-lock · pyproject · D-43.
