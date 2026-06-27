
from fastapi import FastAPI ,Query
from enum import Enum
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For development only
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def read_root():
    return {"Hello": "World"}


@app.post("/",deprecated=True)
async def post():
    return {"message": "This is a POST request"}

@app.put("/ ",description="This endpoint handles PUT requests")
async def put():
    return {"message": "This is a PUT request"}

@app.get("/users")
async def list_users():
    return {"message": "This endpoint returns a list of users"}

@app.get("/users/1", include_in_schema=False)
async def admin_user():
    return {"message": "This endpoint returns the admin user"}

@app.get("/users/{user_id}")
async def get_user(user_id: int):
    return {"user_id": user_id}


@app.get("/area")
async def calc_area(length: float = Query(...) , width: float = Query(...)):
    area = length * width
    return {"area": area}