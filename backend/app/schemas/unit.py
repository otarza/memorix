from typing import Optional, Dict, Any
from pydantic import BaseModel
from app.models.unit import UnitType

# Shared properties
class UnitBase(BaseModel):
    title: Optional[str] = None
    unit_type: Optional[UnitType] = UnitType.TEXT
    content: Optional[Dict[str, Any]] = None
    order_index: Optional[int] = 0

# Properties to receive via API on creation
class UnitCreate(UnitBase):
    title: str
    course_id: int
    unit_type: UnitType
    content: Dict[str, Any]

# Properties to receive via API on update
class UnitUpdate(UnitBase):
    pass

class UnitInDBBase(UnitBase):
    id: int
    course_id: int

    class Config:
        from_attributes = True

# Additional properties to return via API
class Unit(UnitInDBBase):
    pass
