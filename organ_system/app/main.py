from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import (
    donor_routes,
    recipient_routes,
    organ_routes,
    allocation_routes,
    hospital_routes,
    transport_routes,
)
from app.core.logger import get_logger

logger = get_logger("main")

app = FastAPI(
    title="Viability-Aware Organ Transplant Allocation & Logistics System",
    version="1.0.0",
    description="Production-grade organ allocation system with viability, risk, and fraud detection engines.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(donor_routes.router)
app.include_router(recipient_routes.router)
app.include_router(organ_routes.router)
app.include_router(hospital_routes.router)
app.include_router(transport_routes.router)
app.include_router(allocation_routes.router)


@app.get("/health", tags=["Health"])
async def health_check():
    return {"status": "ok", "service": "organ-transplant-system"}


@app.on_event("startup")
async def on_startup():
    logger.info("Organ Transplant System starting up.")


@app.on_event("shutdown")
async def on_shutdown():
    logger.info("Organ Transplant System shutting down.")
