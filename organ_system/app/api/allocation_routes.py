import uuid
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.core.database import get_db
from app.models.allocation import Allocation
from app.models.audit_log import AuditLog
from app.schemas.allocation import AllocationResponse, AuditLogResponse
from app.services.allocation_service import run_allocation
from app.core.logger import get_logger

router = APIRouter(tags=["Allocations"])
logger = get_logger(__name__)


@router.post("/allocate/{organ_id}", response_model=AllocationResponse, status_code=201)
async def allocate_organ(organ_id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    allocation = await run_allocation(organ_id, db)
    return allocation


@router.get("/allocations/{organ_id}", response_model=list[AllocationResponse])
async def get_allocations(organ_id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(Allocation).where(Allocation.organ_id == organ_id)
    )
    return result.scalars().all()


@router.get("/audit/{allocation_id}", response_model=list[AuditLogResponse])
async def get_audit(allocation_id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(AuditLog).where(AuditLog.allocation_id == allocation_id)
    )
    logs = result.scalars().all()
    return logs
