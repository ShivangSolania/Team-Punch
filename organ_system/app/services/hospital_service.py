import uuid
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from fastapi import HTTPException

from app.models.hospital import Hospital
from app.schemas.hospital import HospitalCreate
from app.core.logger import get_logger

logger = get_logger(__name__)


async def create_hospital(data: HospitalCreate, db: AsyncSession) -> Hospital:
    hospital = Hospital(
        id=uuid.uuid4(),
        name=data.name,
        location=data.location,
        icu_beds_available=data.icu_beds_available,
        readiness_score=data.readiness_score,
    )
    db.add(hospital)
    await db.commit()
    await db.refresh(hospital)
    logger.info(f"Hospital created: {hospital.id}")
    return hospital


async def list_hospitals(db: AsyncSession) -> list[Hospital]:
    result = await db.execute(select(Hospital))
    return list(result.scalars().all())


async def get_hospital_by_id(hospital_id: uuid.UUID, db: AsyncSession) -> Hospital:
    hospital = await db.get(Hospital, hospital_id)
    if not hospital:
        raise HTTPException(status_code=404, detail="Hospital not found")
    return hospital
