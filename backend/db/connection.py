import os

from sqlalchemy import create_engine

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:123456@localhost:5433/threat_intelligence_db",
)

engine = create_engine(DATABASE_URL, pool_pre_ping=True)
