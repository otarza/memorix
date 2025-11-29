from sqlalchemy import String, Integer, ForeignKey, Text, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.base import Base
import enum

class UnitType(str, enum.Enum):
    TEXT = "text"
    VIDEO = "video"
    QUIZ = "quiz"
    CODE = "code"

class Unit(Base):
    __tablename__ = "units"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    course_id: Mapped[int] = mapped_column(ForeignKey("courses.id"))
    title: Mapped[str] = mapped_column(String, index=True)
    unit_type: Mapped[UnitType] = mapped_column(String) # Storing enum as string for simplicity in DB
    content: Mapped[dict] = mapped_column(JSON) # Flexible content storage
    order_index: Mapped[int] = mapped_column(Integer, default=0)

    # Relationships
    course = relationship("Course", back_populates="units")
