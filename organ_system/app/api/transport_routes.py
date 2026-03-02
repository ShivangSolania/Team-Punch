from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.schemas.transport import TransportStart, TransportUpdate, TransportResponse
from app.services.transport_service import start_transport, update_transport

router = APIRouter(prefix="/transport", tags=["Transport"])


@router.post("/start", response_model=TransportResponse, status_code=201)
async def begin_transport(data: TransportStart, db: AsyncSession = Depends(get_db)):
    return await start_transport(data, db)


@router.post("/update", response_model=TransportResponse)
async def record_transport_update(data: TransportUpdate, db: AsyncSession = Depends(get_db)):
    return await update_transport(data, db)
