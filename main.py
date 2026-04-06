from fastapi import FastAPI
from database import Base, engine
from routes import users, resources, bookings

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(users.router, prefix="/api/v1")
app.include_router(resources.router, prefix="/api/v1")
app.include_router(bookings.router, prefix="/api/v1")

@app.get("/")
def root():
    return {"message": "Booking API running"}