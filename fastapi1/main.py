from fastapi import FastAPI
from fastapi1.routes import users_routes, professors_routes

app = FastAPI(
    title="University API",
    description="FastAPI with PostgreSQL (SQLAlchemy) for Users and Professors. Swagger available at /docs.",
    version="2.0.0",
)

# Routers
app.include_router(users_routes.router)
app.include_router(professors_routes.router)

@app.get("/")
def root():
    return {"message": "API is working", "docs": "/docs"}
