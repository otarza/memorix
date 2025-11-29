from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api import deps
from app.models.user import User
from app.schemas.progress import Progress as ProgressSchema, ProgressCreate
from app.schemas.unit import Unit as UnitSchema
from app.services.progress import progress as progress_crud
from app.services.unit import unit as unit_crud

router = APIRouter()

@router.get("/due", response_model=List[UnitSchema])
async def get_due_units(
    db: AsyncSession = Depends(deps.get_db),
    limit: int = 20,
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get units due for review.
    """
    # Get progress records that are due
    due_progress = await progress_crud.get_due_cards(db, user_id=current_user.id, limit=limit)
    
    # Fetch the actual units
    # Note: In a real app, we might want to do a join in the DB query for efficiency
    units = []
    for p in due_progress:
        unit = await unit_crud.get(db, id=p.unit_id)
        if unit:
            units.append(unit)
            
    # If we don't have enough due cards, we could fetch new cards (not implemented yet)
    return units

@router.post("/review", response_model=ProgressSchema)
async def review_card(
    *,
    db: AsyncSession = Depends(deps.get_db),
    review_in: ProgressCreate,
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Record a review for a unit.
    """
    # Verify unit exists
    unit = await unit_crud.get(db, id=review_in.unit_id)
    if not unit:
        raise HTTPException(status_code=404, detail="Unit not found")
        
    progress = await progress_crud.record_review(
        db, 
        user_id=current_user.id, 
        unit_id=review_in.unit_id, 
        quality=review_in.quality
    )
    return progress
