from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api import deps
from app.models.user import User
from app.schemas.course import Course as CourseSchema, CourseCreate, CourseUpdate
from app.services.course import course as course_crud

router = APIRouter()

@router.get("/", response_model=List[CourseSchema])
async def read_courses(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Retrieve courses.
    """
    courses = await course_crud.get_multi(db, skip=skip, limit=limit)
    return courses

@router.post("/", response_model=CourseSchema)
async def create_course(
    *,
    db: AsyncSession = Depends(deps.get_db),
    course_in: CourseCreate,
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Create new course.
    """
    course = await course_crud.create(db=db, obj_in=course_in, instructor_id=current_user.id)
    return course

@router.get("/{id}", response_model=CourseSchema)
async def read_course(
    *,
    db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get course by ID.
    """
    course = await course_crud.get(db=db, id=id)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    return course

@router.put("/{id}", response_model=CourseSchema)
async def update_course(
    *,
    db: AsyncSession = Depends(deps.get_db),
    id: int,
    course_in: CourseUpdate,
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Update a course.
    """
    course = await course_crud.get(db=db, id=id)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    if course.instructor_id != current_user.id:
        raise HTTPException(status_code=400, detail="Not enough permissions")
    course = await course_crud.update(db=db, db_obj=course, obj_in=course_in)
    return course

@router.delete("/{id}", response_model=CourseSchema)
async def delete_course(
    *,
    db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Delete a course.
    """
    course = await course_crud.get(db=db, id=id)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    if course.instructor_id != current_user.id:
        raise HTTPException(status_code=400, detail="Not enough permissions")
    course = await course_crud.remove(db=db, id=id)
    return course
