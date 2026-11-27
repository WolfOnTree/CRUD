from fastapi import FastAPI

from app.routers import users, tasks, analytics

app = FastAPI()

app.include_router(tasks.router)
app.include_router(users.router)
app.include_router(analytics.router)

