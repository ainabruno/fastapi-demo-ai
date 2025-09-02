from fastapi import FastAPI
from app.routes import health, ai, weather

app = FastAPI(
    title="FastAPI Demo AI",
    description="API de démonstration avec FastAPI, AI et intégration API externe",
    version="1.0.0"
)

# Inclure les routes
app.include_router(health.router)
app.include_router(ai.router)
app.include_router(weather.router)
