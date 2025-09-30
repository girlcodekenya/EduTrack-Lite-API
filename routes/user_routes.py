from fastapi import APIRouter, HTTPException
from schemas.user import User

router = APIRouter()

users = []

@router.post("/", response_model=User)
def create_user(user: User):
    for u in users:
        if u.id == user.id:
            raise HTTPException(status_code=400, detail="User already exists")
    users.append(user)
    return user

@router.get("/", response_model=list[User])
def get_users():
    return users

@router.get("/{user_id}", response_model=User)
def get_user(user_id: int):
    for u in users:
        if u.id == user_id:
            return u
    raise HTTPException(status_code=404, detail="User not found")

@router.put("/{user_id}", response_model=User)
def update_user(user_id: int, updated_user: User):
    for i, u in enumerate(users):
        if u.id == user_id:
            users[i] = updated_user
            return updated_user
    raise HTTPException(status_code=404, detail="User not found")

@router.delete("/{user_id}")
def delete_user(user_id: int):
    for i, u in enumerate(users):
        if u.id == user_id:
            users.pop(i)
            return {"message": "User deleted"}
    raise HTTPException(status_code=404, detail="User not found")

@router.post("/{user_id}/deactivate")
def deactivate_user(user_id: int):
    for u in users:
        if u.id == user_id:
            u.is_active = False
            return {"message": "User deactivated"}
    raise HTTPException(status_code=404, detail="User not found")
