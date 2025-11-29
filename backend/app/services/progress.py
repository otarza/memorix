from typing import List, Optional
from datetime import datetime
from sqlalchemy import select, and_
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.progress import UserProgress
from app.schemas.progress import ProgressCreate
from app.core.spaced_repetition import spaced_repetition

class CRUDProgress:
    async def get_by_user_and_unit(
        self, db: AsyncSession, *, user_id: int, unit_id: int
    ) -> Optional[UserProgress]:
        result = await db.execute(
            select(UserProgress).filter(
                UserProgress.user_id == user_id,
                UserProgress.unit_id == unit_id
            )
        )
        return result.scalars().first()

    async def get_due_cards(
        self, db: AsyncSession, *, user_id: int, limit: int = 20
    ) -> List[UserProgress]:
        now = datetime.utcnow()
        result = await db.execute(
            select(UserProgress)
            .filter(
                UserProgress.user_id == user_id,
                UserProgress.next_review_at <= now
            )
            .order_by(UserProgress.next_review_at)
            .limit(limit)
        )
        return result.scalars().all()

    async def record_review(
        self, db: AsyncSession, *, user_id: int, unit_id: int, quality: int
    ) -> UserProgress:
        # Get existing progress or create new
        progress = await self.get_by_user_and_unit(db, user_id=user_id, unit_id=unit_id)
        
        if not progress:
            # First time seeing this card
            progress = UserProgress(
                user_id=user_id,
                unit_id=unit_id,
                box=0,
                ease_factor=2.5,
                interval_days=0.0,
                last_reviewed_at=None,
                next_review_at=datetime.utcnow() # Due immediately if new? Or handled differently.
            )
            # For new cards, we calculate first interval based on this first review
            last_interval = 0.0
            last_ease_factor = 2.5
            last_box = 0
            db.add(progress)
        else:
            last_interval = progress.interval_days
            last_ease_factor = progress.ease_factor
            last_box = progress.box

        # Calculate next schedule
        next_interval, next_ease_factor, next_box = spaced_repetition.calculate_next_review(
            quality, last_interval, last_ease_factor, last_box
        )
        
        # Update progress
        progress.box = next_box
        progress.ease_factor = next_ease_factor
        progress.interval_days = next_interval
        progress.last_reviewed_at = datetime.utcnow()
        progress.next_review_at = datetime.utcnow() + timedelta(days=next_interval)
        
        await db.commit()
        await db.refresh(progress)
        return progress

progress = CRUDProgress()
