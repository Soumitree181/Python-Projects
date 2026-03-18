from fastapi import FastAPI
from app.database.connection import engine
from app.database.base import Base
from app.models import user,user_role
from app.api.routes import auth
from app.api.routes import user_role
from app.api.routes import hostel
from app.api.routes import room
from app.api.routes import bed

app = FastAPI(title="Hostel Management API")

Base.metadata.create_all(bind=engine)

app.include_router(auth.router)
app.include_router(user_role.router)
app.include_router(hostel.router)
app.include_router(room.router)
app.include_router(bed.router)

@app.get("/")
def root():
    return {"message": "Hostel Management API running 🚀"}