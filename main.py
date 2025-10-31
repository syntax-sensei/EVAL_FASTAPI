from fastapi import FastAPI
from routers import admin, user
from database import Base, engine
import routers.admin as admin_router
import routers.user as user_router

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(admin_router.router)
app.include_router(user_router.router)
