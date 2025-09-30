from schemas.user import User

users: list[User] = []

def create_user(user: User) -> User:
    for u in users:
        if u.id == user.id:
            raise ValueError("User already exists")
    users.append(user)
    return user

def get_users() -> list[User]:
    return users

def get_user(user_id: int) -> User | None:
    return next((u for u in users if u.id == user_id), None)

def update_user(user_id: int, updated_user: User) -> User | None:
    for i, u in enumerate(users):
        if u.id == user_id:
            users[i] = updated_user
            return updated_user
    return None

def delete_user(user_id: int) -> bool:
    for i, u in enumerate(users):
        if u.id == user_id:
            users.pop(i)
            return True
    return False

def deactivate_user(user_id: int) -> bool:
    for u in users:
        if u.id == user_id:
            u.is_active = False
            return True
    return False
