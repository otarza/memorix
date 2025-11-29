from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api import deps
from app.models.user import User
from app.schemas.unit import Unit as UnitSchema, UnitCreate, UnitUpdate
from app.services.unit import unit as unit_crud
from app.services.course import course as course_crud

router = APIRouter()

@router.get("/", response_model=List[UnitSchema])
async def read_units(
    course_id: int,
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Retrieve units for a specific course.
    """
    # Check if course exists
    course = await course_crud.get(db=db, id=course_id)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
        
    units = await unit_crud.get_multi_by_course(db, course_id=course_id, skip=skip, limit=limit)
    return units

@router.post("/", response_model=UnitSchema)
async def create_unit(
    *,
    db: AsyncSession = Depends(deps.get_db),
    unit_in: UnitCreate,
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Create new unit.
    """
    # Check if course exists and user is instructor
    course = await course_crud.get(db=db, id=unit_in.course_id)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    if course.instructor_id != current_user.id:
        raise HTTPException(status_code=400, detail="Not enough permissions")
        
    unit = await unit_crud.create(db=db, obj_in=unit_in)
    return unit

@router.get("/{id}", response_model=UnitSchema)
async def read_unit(
    *,
    db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get unit by ID.
    """
    unit = await unit_crud.get(db=db, id=id)
    if not unit:
        raise HTTPException(status_code=404, detail="Unit not found")
    return unit

@router.put("/{id}", response_model=UnitSchema)
async def update_unit(
    *,
    db: AsyncSession = Depends(deps.get_db),
    id: int,
    unit_in: UnitUpdate,
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Update a unit.
    """
    unit = await unit_crud.get(db=db, id=id)
    if not unit:
        raise HTTPException(status_code=404, detail="Unit not found")
        
    course = await course_crud.get(db=db, id=unit.course_id)
    if course.instructor_id != current_user.id:
        raise HTTPException(status_code=400, detail="Not enough permissions")
        
    unit = await unit_crud.update(db=db, db_obj=unit, obj_in=unit_in)
    return unit

@router.delete("/{id}", response_model=UnitSchema)
async def delete_unit(
    *,
    db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Delete a unit.
    """
    unit = await unit_crud.get(db=db, id=id)
    if not unit:
        raise HTTPException(status_code=404, detail="Unit not found")
        
    course = await course_crud.get(db=db, id=unit.course_id)
    if course.instructor_id != current_user.id:
        raise HTTPException(status_code=400, detail="Not enough permissions")
        
    unit = await unit_crud.remove(db=db, id=id)
    return unit
