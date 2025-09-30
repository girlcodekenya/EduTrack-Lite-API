from pydantic import BaseModel
from datetime import date

class Enrollment(BaseModel):
    id: int
    user_id: int
    course_id: int
    enrolled_date: date
    completed: bool = False
