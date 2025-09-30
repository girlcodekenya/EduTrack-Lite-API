from fastapi import APIRouter, HTTPException
from schemas.course import Course
from services import course_service

router = APIRouter()

@router.post("/", response_model=Course)
def create_course(course: Course):
    try:
        return course_service.create_course(course)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/", response_model=list[Course])
def get_courses():
    return course_service.get_courses()

@router.get("/{course_id}", response_model=Course)
def get_course(course_id: int):
    course = course_service.get_course(course_id)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    return course

@router.put("/{course_id}", response_model=Course)
def update_course(course_id: int, updated_course: Course):
    course = course_service.update_course(course_id, updated_course)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    return course

@router.delete("/{course_id}")
def delete_course(course_id: int):
    success = course_service.delete_course(course_id)
    if not success:
        raise HTTPException(status_code=404, detail="Course not found")
    return {"message": "Course deleted"}

@router.post("/{course_id}/close")
def close_enrollment(course_id: int):
    success = course_service.close_enrollment(course_id)
    if not success:
        raise HTTPException(status_code=404, detail="Course not found")
    return {"message": "Course enrollment closed"}

@router.get("/{course_id}/users", response_model=list)
def get_course_users(course_id: int):
    return course_service.get_course_users(course_id)