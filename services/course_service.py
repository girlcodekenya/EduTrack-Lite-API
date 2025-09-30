from schemas.course import Course
from schemas.user import User
from schemas.enrollment import Enrollment
from services.user_service import users

courses: list[Course] = []
enrollments: list[Enrollment] = []

def create_course(course: Course) -> Course:
    for c in courses:
        if c.id == course.id:
            raise ValueError("Course already exists")
    courses.append(course)
    return course

def get_courses() -> list[Course]:
    return courses

def get_course(course_id: int) -> Course | None:
    return next((c for c in courses if c.id == course_id), None)

def update_course(course_id: int, updated_course: Course) -> Course | None:
    for i, c in enumerate(courses):
        if c.id == course_id:
            courses[i] = updated_course
            return updated_course
    return None

def delete_course(course_id: int) -> bool:
    for i, c in enumerate(courses):
        if c.id == course_id:
            courses.pop(i)
            return True
    return False

def close_enrollment(course_id: int) -> bool:
    for c in courses:
        if c.id == course_id:
            c.is_open = False
            return True
    return False

def get_course_users(course_id: int) -> list[User]:
    course_users = []
    for e in enrollments:
        if e.course_id == course_id:
            for u in users:
                if u.id == e.user_id:
                    course_users.append(u)
    return course_users
