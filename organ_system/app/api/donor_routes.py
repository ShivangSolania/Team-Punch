import uuid
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.core.database import get_db
from app.models.donor import Donor
from app.schemas.donor import DonorCreate, DonorResponse
from app.core.logger import get_logger

router = APIRouter(prefix="/donors", tags=["Donors"])
logger = get_logger(__name__)


@router.post("/", response_model=DonorResponse, status_code=201)
async def create_donor(data: DonorCreate, db: AsyncSession = Depends(get_db)):
    donor = Donor(
        id=uuid.uuid4(),
        name=data.name,
        blood_group=data.blood_group,
        age=data.age,
    )
    db.add(donor)
    await db.commit()
    await db.refresh(donor)
    logger.info(f"Donor created: {donor.id}")
    return donor


@router.get("/", response_model=list[DonorResponse])
async def list_donors(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Donor))
    return result.scalars().all()
