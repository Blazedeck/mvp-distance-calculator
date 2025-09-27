from sqlalchemy import Column, Integer, Float, DateTime
from sqlalchemy.sql import func
from pydantic import BaseModel
from datetime import datetime
from .database import Base

# Modelo SQLAlchemy
class CalculoDistancia(Base):
    __tablename__ = "calculos_distancia"

    id = Column(Integer, primary_key=True, index=True)
    lat1 = Column(Float, nullable=False)
    lon1 = Column(Float, nullable=False)
    lat2 = Column(Float, nullable=False)
    lon2 = Column(Float, nullable=False)
    distancia_km = Column(Float, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

# Modelos Pydantic para API
class CalculoDistanciaRequest(BaseModel):
    lat1: float
    lon1: float
    lat2: float
    lon2: float

class CalculoDistanciaResponse(BaseModel):
    id: int
    lat1: float
    lon1: float
    lat2: float
    lon2: float
    distancia_km: float
    created_at: datetime

    class Config:
        from_attributes = True

class DistanciaSimples(BaseModel):
    distancia_km: float

class EstatisticasResponse(BaseModel):
    total_calculos: int
    distancia_media: float
    distancia_maxima: float
    distancia_minima: float

