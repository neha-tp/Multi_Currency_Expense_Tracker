import os
from dotenv import load_dotenv

load_dotenv()

# MongoDB connection details
MONGODB_URI=os.getenv("MONGODB_URI", "mongodb://localhost:27017").strip()
MONGODB_DB=os.getenv("MONGODB_DB", "expense_db").strip()

# App settings
HOME_CURRENCY=os.getenv("HOME_CURRENCY", "INR").upper().strip()

# FX providers
FX_LATEST_BASEURL=os.getenv("FX_LATEST_BASEURL", "https://open.er-api.com/v6/latest").rstrip("/")
FX_HISTORICAL_BASEURL=os.getenv("FX_HISTORICAL_BASEURL", "https://api.exchangerate.host/historical").rstrip("/")
FX_HISTORICAL_ACCESS_KEY=os.getenv("FX_HISTORICAL_ACCESS_KEY", "").strip()

# Cache TTL for latest rates (seconds)
FX_CACHE_TTL_SECONDS=int(os.getenv("FX_CACHE_TTL_SECONDS", "3600"))
