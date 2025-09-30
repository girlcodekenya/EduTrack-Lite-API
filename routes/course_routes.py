from fastapi import APIRouter, HTTPException
from schemas.course import Course
from schemas.enrollment import Enrollment
from routes.user_routes import users

router = APIRouter()

courses = []
enrollments = []

@router.post("/", response_model=Course)
def create_course(course: Course):
    for c in courses:
        if c.id == course.id:
            raise HTTPException(status_code=400, detail="Course already exists")
    courses.append(course)
    return course

@router.get("/", response_model=list[Course])
def get_courses():
    return courses

@router.get("/{course_id}", response_model=Course)
def get_course(course_id: int):
    for c in courses:
        if c.id == course_id:
            return c
    raise HTTPException(status_code=404, detail="Course not found")

@router.put("/{course_id}", response_model=Course)
def update_course(course_id: int, updated_course: Course):
    for i, c in enumerate(courses):
        if c.id == course_id:
            courses[i] = updated_course
            return updated_course
    raise HTTPException(status_code=404, detail="Course not found")

@router.delete("/{course_id}")
def delete_course(course_id: int):
    for i, c in enumerate(courses):
        if c.id == course_id:
            courses.pop(i)
            return {"message": "Course deleted"}
    raise HTTPException(status_code=404, detail="Course not found")

@router.post("/{course_id}/close")
def close_enrollment(course_id: int):
    for c in courses:
        if c.id == course_id:
            c.is_open = False
            return {"message": "Course enrollment closed"}
    raise HTTPException(status_code=404, detail="Course not found")

@router.get("/{course_id}/users", response_model=list)
def get_course_users(course_id: int):
    course_users = []
    for e in enrollments:
        if e.course_id == course_id:
            for u in users:
                if u.id == e.user_id:
                    course_users.append(u)
    return course_users
