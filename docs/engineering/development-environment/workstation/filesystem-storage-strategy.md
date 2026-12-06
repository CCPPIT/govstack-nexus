# استراتيجية نظام الملفات وتخزين المشروع (Filesystem & Storage Strategy)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | استراتيجية نظام الملفات وتخزين المشروع |
| **معرف الوثيقة** | MVB-PH11.1.2-WSA-014 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.2 — ضمن 11.1 (معتمدة ببوابة §22) |

## الغرض

معمارية التخزين (§16): معايير الموقع الستة والمخطط المقترح والممنوعات الأربع — **Proposed Directory Layout: `Development/ └── govstack-nexus/`** (حرفياً).

## النطاق

التصميم — **بلا إنشاء Project Directories** (§23 حرفياً: Creating Project Directories محظور) — المخطط اقتراح موضع لا أمر إنشاء.

## التفاصيل التقنية

### معايير الموقع الستة (§16 حرفياً — بالربط الفعلي)

| المعيار | الربط الفعلي |
|---|---|
| Stable File Access | بلا مزامنة حية على ملفات التشغيل (الممنوع الثالث) |
| Fast Read/Write | SSD مطلوب حرفياً (§4.1/§5.1) |
| Reliable Git Operations | بلا مسارات مشاكل صلاحيات (الممنوع الرابع) |
| Adequate Disk Capacity | حسب الملف الشخصي ([WSA-003](hardware-requirements-matrix.md)) |
| Backup Compatibility | ضمن [استراتيجية النسخ WSA-016](backup-recovery-strategy.md) |
| No Unnecessary Synchronization Conflicts | Cloud Sync خارج ملفات التشغيل الحية |

### المخطط المقترح (§16 حرفياً — بلا إنشاء)

```text
Development/
└── govstack-nexus/
```

مسار قصير وثابت خارج الأدلة الحساسة — **الممنوعات الأربع (§16 حرفياً)**: 1) **مسارات طويلة بشكل مفرط** (حدود Windows MAX_PATH وعمق node_modules) · 2) **مزامنة ملفات قواعد البيانات المؤقتة مع خدمات Cloud Sync** (nexus_pgdata وحاويات الاختبار خارج المزامنة) · 3) **تخزين ملفات Secrets داخل Repository** (.env مجهول ومتجمّد) · 4) **وضع المشروع داخل مسارات تتسبب في مشاكل صلاحيات أو أداء** (خارج Program Files ومسارات النظام المحمية).

### الربط بالتوافق

توافق المسارات (Path Compatibility — DERS-003) وفواصل / القياسية داخل الأوامر الموثقة — والاستنساخ الفعلي يجري بأمر clone الموثق (DEA-010 خطوة 1) عند موافقة مستقلة.

## الاعتماديات

[ADR-11135 موقع تخزين المشروع](../../../decisions/ADR-11135-project-storage-location.md) · [Git WSA-007](git-workstation-strategy.md) · [النسخ WSA-016](backup-recovery-strategy.md).

## معايير القبول

- **AC-15**: تحديد Filesystem Strategy — المعايير الستة والمخطط والممنوعات الأربع أعلاه.
- صفر إنشاء أدلة مشروع (§23 حرفياً) — المخطط تصميم حصراً.

## المراجع

1. [مواصفة المحطة WSA-001](workstation-architecture-specification.md).
2. [توافق OS WSA-002](operating-system-architecture.md).
