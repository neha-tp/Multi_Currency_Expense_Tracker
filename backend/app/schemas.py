from pydantic import BaseModel, Field
from datetime import date, datetime, timezone
from typing import Optional, Dict

SUPPORTED_CURRENCIES = ["USD", "EUR", "INR", "JPY", "GBP", "AUD", "CAD", "SGD"]


class ExpenseCreate(BaseModel):
    amount: Decimal = Field(..., gt=0)
    currency: str
    description: str = Field(..., min_length=1, max_length=200)
    expense_date: date

    def normalized(self):
        self.currency = self.currency.upper().strip()
        if self.currency not in SUPPORTED_CURRENCIES:
            raise ValueError("Unsupported currency")
        return self


class ExpenseOut(BaseModel):
    id: str
    amount: Decimal
    currency: str
    description: str
    expense_date: date
    created_at: datetime


class SummaryOut(BaseModel):
    home_currency: str = "INR"
    total_spend: float
    used_historical: bool
    note: Optional[str] = None


class BreakdownOut(BaseModel):
    home_currency: str = "INR"
    totals_by_currency: Dict[str, float]  # currency -> total (in home currency)
