from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import students, rooms, fees, complaints, auth

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(students.router)
app.include_router(rooms.router)
app.include_router(fees.router)
app.include_router(complaints.router)

@app.get("/")
def home():
    return {"message": "HostelHub API chal rahi hai!"}
