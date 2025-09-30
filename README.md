# EduTrack Lite API

A simple course enrollment system built with FastAPI.

## What This Does

This API lets you create users, create courses, and enroll users in courses.

## How to Run

1. Install dependencies:
```bash
pip install fastapi uvicorn pydantic pytest httpx
```

2. Start the server:
```bash
uvicorn main:app --reload
```

3. Open your browser and go to:
```
http://127.0.0.1:8000/docs
```

## How to Test

Run tests with:
```bash
pytest
```

## What You Can Do

### Users
- Create a user
- Get all users
- Get one user
- Update a user
- Delete a user
- Deactivate a user

### Courses
- Create a course
- Get all courses
- Get one course
- Update a course
- Delete a course
- Close enrollment for a course
- See all users in a course

### Enrollments
- Enroll a user in a course
- Mark a course as completed
- See all enrollments for a user
- See all enrollments

## Example Usage

Go to http://127.0.0.1:8000/docs and try this:

1. Create a user with id 1
2. Create a course with id 1
3. Enroll user 1 in course 1

## Project Structure

```
main.py                 
schemas/                
  user.py
  course.py
  enrollment.py
routes/                 
  user_routes.py
  course_routes.py
  enrollment_routes.py
services/               
  user_service.py
  course_service.py
  enrollment_service.py
tests/                  
  test_users.py
  test_courses.py
  test_enrollments.py
```