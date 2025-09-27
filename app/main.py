from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers.health import router as health_router
from app.routers.power import router as power_router
from app.routers.risk import router as risk_router

app = FastAPI(title="Weather Risk API", version="0.8.0-day8")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], allow_credentials=True,
    allow_methods=["*"], allow_headers=["*"]
)

app.include_router(health_router)
app.include_router(power_router)
app.include_router(risk_router)

