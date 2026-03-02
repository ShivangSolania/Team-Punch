import uuid
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.core.database import get_db
from app.models.organ import Organ, OrganStatus
from app.schemas.organ import OrganCreate, OrganResponse
from app.core.logger import get_logger

router = APIRouter(prefix="/organs", tags=["Organs"])
logger = get_logger(__name__)


@router.post("/", response_model=OrganResponse, status_code=201)
async def register_organ(data: OrganCreate, db: AsyncSession = Depends(get_db)):
    organ = Organ(
        id=uuid.uuid4(),
        donor_id=data.donor_id,
        organ_type=data.organ_type,
        blood_group=data.blood_group,
        retrieval_timestamp=data.retrieval_timestamp,
        max_viability_hours=data.max_viability_hours,
        status=OrganStatus.available,
    )
    db.add(organ)
    await db.commit()
    await db.refresh(organ)
    logger.info(f"Organ registered: {organ.id}")
    return organ


@router.get("/", response_model=list[OrganResponse])
async def list_organs(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Organ))
    return result.scalars().all()
