from fastapi import FastAPI ,HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI()

class User(BaseModel):
    id: int
    username: str
    email: str

users=[
    User(id=1, username="admin", email="admin@test.com"),
    User(id=2, username="developer", email="dev@test.com")
]

@app.get("/users", response_model=List[User])
def get_all_users():
    return users

@app.get("/users/{user_id}", response_model=User)
def get_user_by_id(user_id: int):
    user = next((u for u in users if u.id == user_id), None)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@app.post("/create_user", response_model=User)
def create_user(new_user: User):
    users.append(new_user)
    return new_user




