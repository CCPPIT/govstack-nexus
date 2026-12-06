# مواصفة عقود الأوامر والاستعلامات (Command & Query Contracts)

| الحقل | القيمة |
|---|---|
| **عنوان الوثيقة** | عقود Commands وQueries واستراتيجية CQRS الخفيف — GOVSTACK NEXUS |
| **معرف الوثيقة** | MVB-PH10.6-DOC-11 |
| **الخرج المرتبط** | DA-011 — Command & Query Contracts |
| **الإصدار / الحالة** | 1.0 — Proposed (مطابق للتنفيذ) |
| **المالك** | مالك المنتج / قائد هندسة المستودع |
| **المرحلة** | MVB-PH10.6 — هندسة طبقات Domain وApplication |
| **تاريخ الإنشاء / آخر تحديث** | 2026-12-04 |

## الغرض

اعتماد نمط الأوامر والاستعلامات بمعايير الكود المنفذ، وقرار CQRS الخفيف، وقواعد Handler.

## النطاق

- **يشمل:** معايير Command/Query، قواعد Handler الست، قرار CQRS.
- **لا يشمل:** مخططات قواعد بيانات منفصلة (رفض صريح).

## التفاصيل التقنية

### 1) معايير Command (من الكود المنفذ)

1. `@dataclass(frozen=True)` — ثابت لا يُعدل بعد الإنشاء.
2. يحمل **ما يلزم حالة الاستخدام ولا شيء غيره** (RegisterUserCommand: 5 حقول فقط).
3. المدخلات خام — التحقق مسؤولية المجال عبر VOs (لا Regex في الأمر).
4. تسمية `فعل + اسم + Command` (RegisterUserCommand).
5. لا أعلاه HTTP ولا Request Object إطلاقاً.

### 2) معايير Query

1. نفس الانضباط: frozen dataclass تسمية `فعل/جلب + اسم + Query` (GetUserQuery).
2. **لا تعدل Business State إطلاقاً** (§7.3 حرفياً) — قراءة عبر عقد المستودع أو Query مخصصة (DOC-12).
3. المخرجات DTO لا كيانات مجال خاماً (UserDTO.from_entity).

### 3) قرار CQRS الخفيف (§7.4 — معتمد)

CQRS **بصورة خفيفة داخل Modular Monolith**: فصل منطقي (Commands تمر بالمجال والمستودعات، Queries تقرأ مباشرة عبر العقود أو Read Paths مخصصة مستقبلاً) — **بنفس قاعدة البيانات**، وبلا Microservices وبلا Event Sourcing (D-21 المؤجل عند الحاجة الموثقة).

### 4) قواعد Handler الست (§8)

1. مسؤولية واحدة لكل Handler (أمر أو استعلام واحد).
2. لا قواعد أعمال معقدة بدل Domain (التنسيق حصراً).
3. لا HTTP Response ولا Django Request في أي سطر.
4. الاعتماديات حقن عبر الباني (النموذج المنفذ).
5. قابل للاختبار **دون تشغيل HTTP Server** — Fakes للمستودعات في الاختبارات.
6. تدفق موحد: Command DTO → Handler → Aggregate → Repository Contract → Infrastructure.

## الاعتماديات

- [application-layer-spec.md](application-layer-spec.md) · [repository-contracts.md](repository-contracts.md).

## معايير القبول المرتبطة

| المعيار | كيف تحققه هذه الوثيقة |
|---|---|
| اعتماد Command/Query Strategy | المعايير + CQRS الخفيف + قواعد Handler |

## المراجع

1. خطة MVB-PH10.6 (§7.2–7.4، §8).
2. [../../../apps/backend/modules/identity_access/application/queries/get_user.py](../../../apps/backend/modules/identity_access/application/queries/get_user.py).
