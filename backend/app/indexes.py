from db import db

async def ensure_indexes():
    await db["fx_rate_cache"].create_index(
        [("base_currency", 1), ("fx_date", 1)],
        unique=True,
        name="uq_base_date"
    )

    await db["expenses"].create_index([("expense_date", -1)], name="idx_expense_date")
    await db["expenses"].create_index([("created_at", -1)], name="idx_created_at")
    await db["expenses"].create_index([("currency", 1)], name="idx_currency")
