from sqlalchemy import (
    Boolean,
    Column,
    DateTime,
    Float,
    Integer,
    MetaData,
    String,
    Table,
    func,
)

metadata = MetaData()

threat_logs = Table(
    "threat_logs",
    metadata,
    Column("id", Integer, primary_key=True, autoincrement=True),
    Column("source_ip", String(45), nullable=False),
    Column("destination_ip", String(45), nullable=False),
    Column("timestamp", DateTime(timezone=True), server_default=func.now()),
    Column("anomaly_score", Float, nullable=False),
    Column("is_anomaly", Boolean, nullable=False),
    Column("classification", String(100), nullable=False),
    Column("risk_level", String(20), nullable=False),
)


def create_tables():
    from db.connection import engine

    metadata.create_all(engine)
