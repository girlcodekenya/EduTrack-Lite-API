from fastapi import APIRouter, HTTPException
from schemas.enrollment import Enrollment
from routes.user_routes import users
from routes.course_routes import courses, enrollments
from datetime import date

router = APIRouter()

@router.post("/", response_model=Enrollment)
def enroll_user(enrollment: Enrollment):
    user = next((u for u in users if u.id == enrollment.user_id), None)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    if not user.is_active:
        raise HTTPException(status_code=400, detail="User is not active")

    course = next((c for c in courses if c.id == enrollment.course_id), None)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    if not course.is_open:
        raise HTTPException(status_code=400, detail="Course is closed")

    for e in enrollments:
        if e.user_id == enrollment.user_id and e.course_id == enrollment.course_id:
            raise HTTPException(status_code=400, detail="User already enrolled in this course")

    enrollment.enrolled_date = date.today()
    enrollments.append(enrollment)
    return enrollment

@router.post("/{enrollment_id}/complete")
def mark_complete(enrollment_id: int):
    for e in enrollments:
        if e.id == enrollment_id:
            e.completed = True
            return {"message": "Course marked as completed"}
    raise HTTPException(status_code=404, detail="Enrollment not found")

@router.get("/user/{user_id}", response_model=list[Enrollment])
def get_user_enrollments(user_id: int):
    return [e for e in enrollments if e.user_id == user_id]

@router.get("/", response_model=list[Enrollment])
def get_all_enrollments():
    return enrollments
