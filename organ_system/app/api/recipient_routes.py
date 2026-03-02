import uuid
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.core.database import get_db
from app.models.recipient import Recipient
from app.schemas.recipient import RecipientCreate, RecipientResponse
from app.core.logger import get_logger

router = APIRouter(prefix="/recipients", tags=["Recipients"])
logger = get_logger(__name__)


@router.post("/", response_model=RecipientResponse, status_code=201)
async def create_recipient(data: RecipientCreate, db: AsyncSession = Depends(get_db)):
    recipient = Recipient(
        id=uuid.uuid4(),
        name=data.name,
        blood_group=data.blood_group,
        urgency_level=data.urgency_level,
        waiting_time_days=data.waiting_time_days,
        distance_km=data.distance_km,
    )
    db.add(recipient)
    await db.commit()
    await db.refresh(recipient)
    logger.info(f"Recipient created: {recipient.id}")
    return recipient


@router.get("/", response_model=list[RecipientResponse])
async def list_recipients(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Recipient))
    return result.scalars().all()
