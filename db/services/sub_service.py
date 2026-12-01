from datetime import datetime
from datetime import date

from sqlalchemy import select, func, update, delete

from db.database import SessionDep
from db.models.models import Subscriptions
from db.schemas.SubscriptionsSchema import SubscriptionSchema


class TrackService:

    def __init__(self, session: SessionDep):
        self.session = session

    async def get_all_subscript(self):
        query = (
            select(Subscriptions)
        )
        res = await self.session.execute(query)
        return res.scalars().all()

    async def add_subscript(self, subscript: SubscriptionSchema):
        new_subscript = Subscriptions(**subscript.model_dump())
        self.session.add(new_subscript)
        return await self.session.commit()

    async def get_stats_at_month(self, start_date: datetime, end_date:datetime):
        query = select(func.sum(Subscriptions.price)).where(Subscriptions.debit_date >= start_date, Subscriptions.debit_date <= end_date)
        res = await self.session.execute(query)
        return res.scalars().one_or_none()

    async def update_subscript(self,subscript_id:int, subscript: SubscriptionSchema):
        query = (
            update(Subscriptions)
            .where(Subscriptions.id == subscript_id)
            .values(**subscript.model_dump())
        )
        await self.session.execute(query)
        return await self.session.commit()

    async def delete_subscript(self,subscript_id:int):
        query = (
            delete(Subscriptions).where(Subscriptions.id == subscript_id)
        )
        await self.session.execute(query)
        return await self.session.commit()