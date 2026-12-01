from datetime import datetime

from fastapi import APIRouter, Depends

from db.schemas.SubscriptionsSchema import SubscriptionSchema
from db.services.sub_service import TrackService

router = APIRouter(
    prefix="/api/v1/subscript",
    tags=["Tracks"],
)

@router.get("/")
async def get_tracks(service: TrackService = Depends(TrackService)):
    return await service.get_all_subscript()

@router.post("/")
async def add_subscript(subscript: SubscriptionSchema,service: TrackService = Depends(TrackService)):
    return await service.add_subscript(subscript)

@router.get("/stats")
async def get_stats( start_date: datetime, end_time:datetime, service: TrackService = Depends(TrackService)):
    return await service.get_stats_at_month(start_date, end_time)

@router.put("/{subscript_id}")
async def update_subscript(subscript_id: int,subscript:SubscriptionSchema, service: TrackService = Depends(TrackService)):
    return await service.update_subscript(subscript_id,subscript)

@router.delete("/{subscript_id}")
async def update_subscript(subscript_id: int,service: TrackService = Depends(TrackService)):
    return await service.delete_subscript(subscript_id)