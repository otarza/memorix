from typing import List, Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.unit import Unit
from app.schemas.unit import UnitCreate, UnitUpdate

class CRUDUnit:
    async def get(self, db: AsyncSession, id: int) -> Optional[Unit]:
        result = await db.execute(select(Unit).filter(Unit.id == id))
        return result.scalars().first()

    async def get_multi_by_course(
        self, db: AsyncSession, *, course_id: int, skip: int = 0, limit: int = 100
    ) -> List[Unit]:
        result = await db.execute(
            select(Unit)
            .filter(Unit.course_id == course_id)
            .order_by(Unit.order_index)
            .offset(skip)
            .limit(limit)
        )
        return result.scalars().all()

    async def create(
        self, db: AsyncSession, *, obj_in: UnitCreate
    ) -> Unit:
        db_obj = Unit(
            title=obj_in.title,
            course_id=obj_in.course_id,
            unit_type=obj_in.unit_type,
            content=obj_in.content,
            order_index=obj_in.order_index
        )
        db.add(db_obj)
        await db.commit()
        await db.refresh(db_obj)
        return db_obj

    async def update(
        self, db: AsyncSession, *, db_obj: Unit, obj_in: UnitUpdate | dict
    ) -> Unit:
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

    async def remove(self, db: AsyncSession, *, id: int) -> Unit:
        result = await db.execute(select(Unit).filter(Unit.id == id))
        obj = result.scalars().first()
        if obj:
            await db.delete(obj)
            await db.commit()
        return obj

unit = CRUDUnit()
