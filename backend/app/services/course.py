from typing import List, Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.course import Course
from app.schemas.course import CourseCreate, CourseUpdate

class CRUDCourse:
    async def get(self, db: AsyncSession, id: int) -> Optional[Course]:
        result = await db.execute(select(Course).filter(Course.id == id))
        return result.scalars().first()

    async def get_multi_by_instructor(
        self, db: AsyncSession, *, instructor_id: int, skip: int = 0, limit: int = 100
    ) -> List[Course]:
        result = await db.execute(
            select(Course)
            .filter(Course.instructor_id == instructor_id)
            .offset(skip)
            .limit(limit)
        )
        return result.scalars().all()

    async def get_multi(
        self, db: AsyncSession, *, skip: int = 0, limit: int = 100
    ) -> List[Course]:
        result = await db.execute(select(Course).offset(skip).limit(limit))
        return result.scalars().all()

    async def create(
        self, db: AsyncSession, *, obj_in: CourseCreate, instructor_id: int
    ) -> Course:
        db_obj = Course(
            title=obj_in.title,
            description=obj_in.description,
            instructor_id=instructor_id
        )
        db.add(db_obj)
        await db.commit()
        await db.refresh(db_obj)
        return db_obj

    async def update(
        self, db: AsyncSession, *, db_obj: Course, obj_in: CourseUpdate | dict
    ) -> Course:
        if isinstance(obj_in, dict):
            update_data = obj_in
        else:
            update_data = obj_in.model_dump(exclude_unset=True)
            
        for field in update_data:
            setattr(db_obj, field, update_data[field])
            
        db.add(db_obj)
        await db.commit()
        await db.refresh(db_obj)
        return db_obj

    async def remove(self, db: AsyncSession, *, id: int) -> Course:
        result = await db.execute(select(Course).filter(Course.id == id))
        obj = result.scalars().first()
        if obj:
            await db.delete(obj)
            await db.commit()
        return obj

course = CRUDCourse()
