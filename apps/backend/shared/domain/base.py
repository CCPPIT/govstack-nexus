"""
============================================================================
أساسات نماذج DDD المشتركة — GOVSTACK NEXUS
Entity / ValueObject / AggregateRoot / DomainEvent
قاعدة معمارية صارمة: هذه الطبقة لا تستورد Django أو HTTP أو ORM إطلاقاً
============================================================================
"""

from __future__ import annotations  # تمكين صيغ التلميحات الحديثة (X | None) داخل التعريفات

from abc import ABC  # استيراد الصنف الأساسي المجرد كعلامة أنماط
from dataclasses import dataclass, field  # استيراد أدوات dataclass لبناء الكائنات القيمية بسرعة
from datetime import datetime, timezone  # استيراد أدوات التاريخ والتوقيت العالمي
from uuid import UUID, uuid4  # استيراد نوع المعرّف الشامل ومولده


@dataclass(frozen=True, kw_only=True)  # كائن قيمة: ثابت بعد الإنشاء وقيمه تحدد هويته
class ValueObject(ABC):  # الصنف الأساسي لكل كائنات القيمة في النظام
    """أساس كائنات القيمة: لا هوية له، تساويه تتم بقيمة حقوله، وثابت (Immutable)."""

    def __eq__(self, other: object) -> bool:  # تجاوز المساواة لتطابق القيم وليس المراجع
        if not isinstance(other, type(self)):  # التحقق أن المقارنة مع نوع مطابق
            return False  # أنواع مختلفة: غير متساويين
        return self == other  # مساواة dataclasses الافتراضية تقارن الحقول بالقيم

    def __hash__(self) -> int:  # تجاوز التلبيد بالاعتماد على قيم الحقول الثابتة
        return hash(tuple(getattr(self, f.name) for f in self.__dataclass_fields__.values()))  # تلبيد مبني على قيم كل الحقول


@dataclass(kw_only=True)  # كيان: له هوية معرّف مستقل عن قيمه
class Entity:  # الصنف الأساسي لكل الكيانات ذات الهوية
    """أساس الكيانات: الهوية عبر id، والمساواة بالمعرّف والنوع لا بالقيم."""

    id: UUID = field(default_factory=uuid4)  # المعرّف الشامل للكيان يولد تلقائياً عند الإنشاء
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))  # زمن الإنشاء بتوقيت UTC
    updated_at: datetime | None = field(default=None)  # زمن آخر تعديل (None إن لم يُعدَّل بعد)

    def touch(self) -> None:  # تحديث ختم التعديل بعد أي تغيير على الكيان
        self.updated_at = datetime.now(timezone.utc)  # تعيين الزمن الحالي بتوقيت UTC

    def __eq__(self, other: object) -> bool:  # مساواة الكيانات بالهوية لا بالقيم
        if not isinstance(other, type(self)):  # التحقق من تطابق النوع أولاً
            return False  # أنواع مختلفة: غير متساويين
        return self.id == other.id  # الكيانان متساويان إن تطابقت الهوية

    def __hash__(self) -> int:  # تلبيد الكيان بالهوية والنوع
        return hash((type(self), self.id))  # تركيبة النوع والمعرّف فريدة


@dataclass(kw_only=True)  # جذر التجمعة: جذر شجرة الاتساق ويحمل أحداث المجال
class AggregateRoot(Entity):  # الصنف الأساسي لكل جذور التجمعة
    """جذر تجمعة: يملك أحداث المجال التي تولّدت داخل التجمعة أثناء دورة حياتها."""

    _domain_events: list["DomainEvent"] = field(default_factory=list, repr=False, compare=False)  # مخزن داخلي لأحداث المجال غير المُنشورة بعد

    def register_event(self, event: "DomainEvent") -> None:  # تسجيل حدث مجال جديد داخل التجمعة
        self._domain_events.append(event)  # إضافة الحث إلى قائمة الانتظار

    def collect_events(self) -> list["DomainEvent"]:  # سحب كل الأحداث المتراكمة لإرسالها (Outbox لاحقاً)
        events = list(self._domain_events)  # نسخ القائمة قبل التفريغ
        self._domain_events.clear()  # تفريغ المخزن بعد السحب لمنع إعادة الإرسال
        return events  # إرجاع الأحداث المجمعة للناشر


@dataclass(frozen=True, kw_only=True)  # حدث مجال: ثابت يمثل حقيقة وقعت في الماضي
class DomainEvent(ABC):  # الصنف الأساسي لكل أحداث المجال
    """أساس أحداث المجال: كل حدث يحمل معرف الجمعية وزمن الوقوع."""

    aggregate_id: UUID  # معرّف التجمعة التي ولّدت الحدث
    occurred_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))  # زمن وقوع الحدث بتوقيت UTC


def utc_now() -> datetime:  # دالة الزمن الموحدة للنظام كله
    return datetime.now(timezone.utc)  # الوقت الحالي بتوقيت UTC (المرجع الوحيد للزمن)
