import uuid
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from fastapi import HTTPException

from app.models.transport_event import TransportEvent
from app.schemas.transport import TransportStart, TransportUpdate
from app.core.logger import get_logger

logger = get_logger(__name__)


async def start_transport(data: TransportStart, db: AsyncSession) -> TransportEvent:
    event = TransportEvent(
        id=uuid.uuid4(),
        organ_id=data.organ_id,
        start_time=data.start_time,
        estimated_arrival=data.estimated_arrival,
        delay_flag=False,
    )
    db.add(event)
    await db.commit()
    await db.refresh(event)
    logger.info(f"Transport started: {event.id} for organ {event.organ_id}")
    return event


async def update_transport(data: TransportUpdate, db: AsyncSession) -> TransportEvent:
    result = await db.execute(
        select(TransportEvent).where(TransportEvent.id == data.transport_event_id)
    )
    event = result.scalars().first()
    if not event:
        raise HTTPException(status_code=404, detail="Transport event not found")

    event.actual_arrival = data.actual_arrival
    event.delay_flag = data.delay_flag

    await db.commit()
    await db.refresh(event)
    logger.info(f"Transport updated: {event.id}, delay={event.delay_flag}")
    return event
