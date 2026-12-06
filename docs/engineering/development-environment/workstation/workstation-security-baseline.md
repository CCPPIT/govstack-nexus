# خط الأساس الأمني للمحطة (Workstation Security Baseline)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | خط الأساس الأمني لمحطة العمل |
| **معرف الوثيقة** | MVB-PH11.1.2-WSA-013 |
| **الإصدار / الحالة** | 1.0 — Proposed — Pending Approval (بوابة §24) |
| **المالك** | فريق هندسة GOVSTACK NEXUS |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 / 2026-12-04 |
| **المرحلة** | MVB-PH11.1.2 — ضمن 11.1 (معتمدة ببوابة §22) |

## الغرض

معمارية الأمن (§15): المجالات العشرة بمتطلباتها الحرفية — **"يجب عدم تعطيل وسائل حماية Windows لتسهيل التطوير دون سبب موثق ومراجعة أمنية"** (حرفياً) — Security First وLeast Privilege (§2).

## النطاق

التصميم — **بلا تعديل إعدادات Windows الأمنية** (§23 حرفياً: Changing Windows Security Settings محظور) — Device Audit NOT PERFORMED.

## التفاصيل التقنية

### المجالات العشرة (§15 حرفياً — بالربط الفعلي)

| المجال الأمني | المتطلب الحرفي | الربط الفعلي |
|---|---|---|
| OS Security Updates | التحديثات مفعلة وعملية | Device Audit المستقبلي يتحقق — بلا تعديل الآن |
| User Account | Least Privilege | مبدأ §2 — حساب غير-مسؤول للتطوير المستقبلي |
| Disk | Device Encryption Assessment | تقييم تشفير الجهاز (BitLocker مثلاً) — تقييم معلق |
| Credentials | Secure Credential Storage | **لا Tokens بملفات المشروع** (WSA-007) — مدير أسرار مستقبلي بقرار |
| Git | No Secret Commits | صفر أسرار مدققاً آلياً + .gitignore قائم |
| Extensions | Trusted Sources | مراجعة الناشرين والصلاحيات والصيانة حرفياً (WSA-005 §7.2) |
| Scripts | Controlled Execution | ExecutionPolicy مضبوطة — بلا تعطيل وسائل الحماية |
| Containers | Image Review | صور Alpine رسمية + .dockerignore + مراجعة دورية بقرار |
| Network | Trusted Connections | شبكات موثوقة للتنزيلات — لا مزودين خارجيين (D-43/D-44) |
| Backups | Encrypted Backup Strategy | تشفير النسخ — [استراتيجية WSA-016](backup-recovery-strategy.md) |

### الحرفية الحاكمة

**"يجب عدم تعطيل وسائل حماية Windows لتسهيل التطوير دون سبب موثق ومراجعة أمنية"** — وأي استثناء أمني مستقبلي: سبب موثق + مراجعة أمنية + قرار ADR — وWorkspace Trust والقواعد الست (§7.4) جزء هذا الخط.

### الحوكمة الأمنية المرتبطة

[DERS-013 التهديدات الثمانية](../requirements/security-requirements.md) (Credential Leakage · Unsafe Containers · ...) · [خط أساس التطوير DEA-011](../development-security-baseline.md) · [governance/security](../../../../governance/security/README.md) · [SECURITY.md](../../../../SECURITY.md).

## الاعتماديات

[ADR-11134 خط أساس أمن المحطة](../../../decisions/ADR-11134-workstation-security-baseline.md) · [متطلبات الأمن DERS-013](../requirements/security-requirements.md) · [VS Code WSA-005](vscode-configuration-strategy.md) (Trusted Sources).

## معايير القبول

- **AC-14**: توثيق Security Baseline — المجالات العشرة أعلاه + الحرفية الحاكمة.
- صفر تعديل إعدادات أمنية — صفر استثناء بلا سبب موثق ومراجعة (§15/§23 حرفياً).

## المراجع

1. [مواصفة المحطة WSA-001](workstation-architecture-specification.md).
2. سجلات ISA ×25 (docs/architecture/backend-integration/).
