from fastapi import FastAPI
from routes import users_routes
from routes import professors_routes

app = FastAPI()

# Routers
app.include_router(users_routes.router)
app.include_router(professors_routes.router)

@app.get("/")
def root():
    return {"message": "API is working"}
