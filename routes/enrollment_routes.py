from fastapi import APIRouter, HTTPException
from schemas.enrollment import Enrollment
from services import enrollment_service

router = APIRouter()

@router.post("/", response_model=Enrollment)
def enroll_user(enrollment: Enrollment):
    try:
        return enrollment_service.enroll_user(enrollment)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/{enrollment_id}/complete")
def mark_complete(enrollment_id: int):
    success = enrollment_service.mark_complete(enrollment_id)
    if not success:
        raise HTTPException(status_code=404, detail="Enrollment not found")
    return {"message": "Course marked as completed"}

@router.get("/user/{user_id}", response_model=list[Enrollment])
def get_user_enrollments(user_id: int):
    return enrollment_service.get_user_enrollments(user_id)

@router.get("/", response_model=list[Enrollment])
def get_all_enrollments():
    return enrollment_service.get_all_enrollments()