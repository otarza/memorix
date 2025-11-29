from datetime import datetime
from typing import Optional
from pydantic import BaseModel

class ProgressBase(BaseModel):
    unit_id: int
    quality: int # 0-5 rating

class ProgressCreate(ProgressBase):
    pass

class ProgressUpdate(ProgressBase):
    pass

class ProgressInDBBase(BaseModel):
    id: int
    user_id: int
    unit_id: int
    box: int
    ease_factor: float
    interval_days: float
    last_reviewed_at: Optional[datetime] = None
    next_review_at: datetime

    class Config:
        from_attributes = True

class Progress(ProgressInDBBase):
    pass
