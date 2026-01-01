from datetime import date, datetime, timezone
from typing import Optional, Dict, Any
from pydantic import BaseModel, Field

# Expense document schema

class ExpenseIn(BaseModel):
    amount: float = Field(..., gt=0)
    currency: str = Field(..., min_length=3, max_length=3)
    description: str = Field(..., min_length=1)
    expense_date: date


class ExpenseOut(ExpenseIn):
    id: str
    created_at: datetime

# FX Rate cache document schema

class FxRateCacheDoc(BaseModel):
    """
    Cache exchange rates for a given base currency and optional date.
    If fx_date is None => "latest" cache.
    If fx_date is set  => historical cache for that date.
    """
    base_currency: str = Field(..., min_length=3, max_length=3)
    fx_date: Optional[date] = None  # None = latest
    rates: Dict[str, float]         # {"USD": 1.0, "EUR": 0.92, ...}
    fetched_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
