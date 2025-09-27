import math
from sqlalchemy.orm import Session
from sqlalchemy import func
from . import models

class DistanceCalculatorService:
    @staticmethod
    def calcular_distancia_haversine(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
        """
        Calcula a distância entre dois pontos na Terra usando a fórmula de Haversine.
        
        Args:
            lat1, lon1: Latitude e longitude do primeiro ponto (em graus)
            lat2, lon2: Latitude e longitude do segundo ponto (em graus).
            
        Returns:
            Distância em quilômetros
        """
        # Raio da Terra em quilômetros
        R = 6371.0
        
        # Converter graus para radianos
        lat1_rad = math.radians(lat1)
        lon1_rad = math.radians(lon1)
        lat2_rad = math.radians(lat2)
        lon2_rad = math.radians(lon2)
        
        # Diferenças
        dlat = lat2_rad - lat1_rad
        dlon = lon2_rad - lon1_rad
        
        # Fórmula de Haversine
        a = (math.sin(dlat / 2) ** 2 + 
             math.cos(lat1_rad) * math.cos(lat2_rad) * math.sin(dlon / 2) ** 2)
        c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
        
        # Distância em quilômetros
        distancia = R * c
        
        return round(distancia, 2)
    
    @staticmethod
    def salvar_calculo(db: Session, lat1: float, lon1: float, lat2: float, lon2: float, distancia: float) -> models.CalculoDistancia:
        """Salva o cálculo no banco de dados"""
        calculo = models.CalculoDistancia(
            lat1=lat1,
            lon1=lon1,
            lat2=lat2,
            lon2=lon2,
            distancia_km=distancia
        )
        
        db.add(calculo)
        db.commit()
        db.refresh(calculo)
        
        return calculo
    
    @staticmethod
    def obter_estatisticas(db: Session) -> dict:
        """Obtém estatísticas dos cálculos realizados"""
        total = db.query(models.CalculoDistancia).count()
        
        if total == 0:
            return {
                "total_calculos": 0,
                "distancia_media": 0.0,
                "distancia_maxima": 0.0,
                "distancia_minima": 0.0
            }
        
        stats = db.query(
            func.avg(models.CalculoDistancia.distancia_km).label('media'),
            func.max(models.CalculoDistancia.distancia_km).label('maxima'),
            func.min(models.CalculoDistancia.distancia_km).label('minima')
        ).first()
        
        return {
            "total_calculos": total,
            "distancia_media": round(stats.media, 2) if stats.media else 0.0,
            "distancia_maxima": stats.maxima if stats.maxima else 0.0,
            "distancia_minima": stats.minima if stats.minima else 0.0
        }

