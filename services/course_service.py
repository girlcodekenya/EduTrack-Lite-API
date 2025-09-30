from schemas.course import Course
from schemas.user import User
from schemas.enrollment import Enrollment

courses = []
enrollments = []

def create_course(course: Course):
    for c in courses:
        if c.id == course.id:
            raise ValueError("Course already exists")
    courses.append(course)
    return course

def get_courses():
    return courses

def get_course(course_id: int):
    return next((c for c in courses if c.id == course_id), None)

def update_course(course_id: int, updated_course: Course):
    for i, c in enumerate(courses):
        if c.id == course_id:
            courses[i] = updated_course
            return updated_course
    return None

def delete_course(course_id: int):
    for i, c in enumerate(courses):
        if c.id == course_id:
            courses.pop(i)
            return True
    return False

def close_enrollment(course_id: int):
    for c in courses:
        if c.id == course_id:
            c.is_open = False
            return True
    return False

def get_course_users(course_id: int):
    from services.user_service import users
    course_users = []
    for e in enrollments:
        if e.course_id == course_id:
            for u in users:
                if u.id == e.user_id:
                    course_users.append(u)
    return course_users