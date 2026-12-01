import datetime
import decimal

from pydantic import BaseModel


class SubscriptionSchema(BaseModel):
    title: str
    price: decimal.Decimal
    debit_date: datetime.datetime
