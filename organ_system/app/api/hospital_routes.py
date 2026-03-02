from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.schemas.hospital import HospitalCreate, HospitalResponse
from app.services.hospital_service import create_hospital, list_hospitals

router = APIRouter(prefix="/hospitals", tags=["Hospitals"])


@router.post("/", response_model=HospitalResponse, status_code=201)
async def add_hospital(data: HospitalCreate, db: AsyncSession = Depends(get_db)):
    return await create_hospital(data, db)


@router.get("/", response_model=list[HospitalResponse])
async def get_hospitals(db: AsyncSession = Depends(get_db)):
    return await list_hospitals(db)
