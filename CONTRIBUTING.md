# دليل المساهمة — GOVSTACK NEXUS

> **اللغة الرسمية للتعليقات والتوثيق في هذا المستودع: العربية.**

## سير العمل المعتمد (Git Workflow — REP-010)

نستخدم نموذج **Trunk-Based Development**:

```
main ←── PR (فرع ميزة قصير العمر)
```

1. **أنشئ فرعاً** من `main` باسم وصفي: `feature/<الميزة>` أو `fix/<العيب>` أو `docs/<الموضوع>`.
2. **التزم بالتزامات صغيرة** بصيغة Conventional Commits:
   - `feat: ...` ميزة جديدة
   - `fix: ...` إصلاح عيب
   - `docs: ...` توثيق
   - `refactor: ...` إعادة هيكلة دون تغيير سلوك
   - `chore: ...` صيانة وإعدادات
   - `test: ...` اختبارات
3. **افتح PR** — القالب الإلزامي يظهر تلقائياً مع قائمة تحقق المعايير العشرة.
4. **CI أخضر** شرط للدمج (هيكل + Backend + Frontend).
5. **مراجعة** معمارٍ واحدة على الأقل لأي تغيير معماري.

## تجهيز بيئة التطوير

```powershell
# على Windows (البيئة الرسمية):
powershell -ExecutionPolicy Bypass -File scripts/development/setup-dev.ps1
# ثم:
docker compose -f infrastructure/docker/docker-compose.yml up -d postgres redis
```

الدليل الكامل: [docs/infrastructure/local-development.md](docs/infrastructure/local-development.md)

## قواعد ذهبية لا تُناقش

1. **تعليق عربي على كل سطر كود** جديد تضيفه.
2. **لا أسرار في Git** — استخدم `.env` المحلي المشتق من `.env.example`.
3. **لا استيراد بين وحدات المجال** — الاتصال عبر الأحداث والعقود.
4. **لا اعتماديات جديدة** دون مبرر مكتوب في وصف الـ PR.
5. **اختبارات مع كل ميزة** — طبقة المجال تُختبر نقية بلا Django.
6. **تنسيق آلي إلزامي**: `pnpm format` + `ruff format` قبل كل التزام — والفحص `format:check` بوابة CI (المرحلة 10.2).

## متطلبات التوثيق

1. كل PR يمس سلوكاً أو بنية → تحديث التوثيق المتأثر **في نفس الـ PR** (Documentation as Code).
2. أي قرار معماري مؤثر → ADR جديد بدورة الحياة الموثقة (Proposed → Approved).
3. أي تغيير مؤثر للمستخدم → إدخال في CHANGELOG.md.
4. كل وثيقة جديدة تلتزم الترويسة والأقسام القياسية (REP-007).

## أين تسأل؟

- قرار معماري؟ راجع [docs/decisions/README.md](docs/decisions/README.md) أولى.
- معيار كود؟ راجع [governance/policies/engineering-standards.md](governance/policies/engineering-standards.md).
- قضايا الأمان؟ عبر قناة SECURITY.md حصراً.
