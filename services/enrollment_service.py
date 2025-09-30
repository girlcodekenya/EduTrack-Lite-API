from datetime import date
from schemas.enrollment import Enrollment
from services.user_service import users
from services.course_service import courses, enrollments

def enroll_user(enrollment: Enrollment) -> Enrollment:
    user = next((u for u in users if u.id == enrollment.user_id), None)
    if not user:
        raise ValueError("User not found")
    if not user.is_active:
        raise ValueError("User is not active")

    course = next((c for c in courses if c.id == enrollment.course_id), None)
    if not course:
        raise ValueError("Course not found")
    if not course.is_open:
        raise ValueError("Course is closed")

    for e in enrollments:
        if e.user_id == enrollment.user_id and e.course_id == enrollment.course_id:
            raise ValueError("User already enrolled in this course")

    enrollment.enrolled_date = date.today()
    enrollments.append(enrollment)
    return enrollment

def mark_complete(enrollment_id: int) -> bool:
    for e in enrollments:
        if e.id == enrollment_id:
            e.completed = True
            return True
    return False

def get_user_enrollments(user_id: int) -> list[Enrollment]:
    return [e for e in enrollments if e.user_id == user_id]

def get_all_enrollments() -> list[Enrollment]:
    return enrollments
