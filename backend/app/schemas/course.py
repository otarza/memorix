from typing import Optional, List
from pydantic import BaseModel

# Shared properties
class CourseBase(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None

# Properties to receive via API on creation
class CourseCreate(CourseBase):
    title: str

# Properties to receive via API on update
class CourseUpdate(CourseBase):
    pass

class CourseInDBBase(CourseBase):
    id: int
    instructor_id: int

    class Config:
        from_attributes = True

# Additional properties to return via API
class Course(CourseInDBBase):
    pass

class CourseWithUnits(Course):
    # units: List[Unit] = [] # To be added later
    pass
