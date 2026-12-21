from pydantic import BaseModel, EmailStr
from fastapi import FastAPI, status

app = FastAPI()

class UserIn(BaseModel):
    full_name: str
    emai_id: EmailStr
    password: str

class UserOut(BaseModel):
    full_name: str
    emai_id: EmailStr    

class UserDB(BaseModel):
    full_name: str
    emai_id: EmailStr
    hashed_password: str

def password_hashing(password: str):
    return "supersecret" + password

def fake_user_creation(user: UserIn):
    hashed_password = password_hashing(user.password)
    db_user = UserDB(**user.model_dump(), hashed_password = hashed_password)
    print("User Saved! ..not really")
    return db_user


@app.post("/user", response_model = UserDB, status_code = 200)
async def db_password(user: UserIn) -> Any:
    user_db = fake_user_creation(user)
    return user_db
