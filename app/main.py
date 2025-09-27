from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List
from . import models, services
from .database import SessionLocal, engine, get_db

# Criar tabelas
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="API de Cálculo de Distância",
    description="API para cálculo de distâncias entre coordenadas geográficas",
    version="1.0.0"
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {
        "message": "API de Cálculo de Distância - MVP Desenvolvimento Back-End Avançado",
        "version": "1.0.0",
        "docs": "/docs"
    }

@app.get("/calculos", response_model=List[models.CalculoDistanciaResponse])
def listar_calculos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Listar histórico de cálculos realizados"""
    calculos = db.query(models.CalculoDistancia).offset(skip).limit(limit).all()
    return calculos

@app.post("/calculos/distancia", response_model=models.DistanciaSimples)
def calcular_distancia(
    calculo_request: models.CalculoDistanciaRequest,
    db: Session = Depends(get_db)
):
    """Calcular distância entre duas coordenadas"""
    # Validar coordenadas
    if not (-90 <= calculo_request.lat1 <= 90) or not (-90 <= calculo_request.lat2 <= 90):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Latitude deve estar entre -90 e 90 graus"
        )
    
    if not (-180 <= calculo_request.lon1 <= 180) or not (-180 <= calculo_request.lon2 <= 180):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Longitude deve estar entre -180 e 180 graus"
        )
    
    # Calcular distância
    distancia = services.DistanceCalculatorService.calcular_distancia_haversine(
        calculo_request.lat1,
        calculo_request.lon1,
        calculo_request.lat2,
        calculo_request.lon2
    )
    
    # Salvar no banco
    services.DistanceCalculatorService.salvar_calculo(
        db,
        calculo_request.lat1,
        calculo_request.lon1,
        calculo_request.lat2,
        calculo_request.lon2,
        distancia
    )
    
    return {"distancia_km": distancia}

@app.get("/calculos/estatisticas", response_model=models.EstatisticasResponse)
def obter_estatisticas(db: Session = Depends(get_db)):
    """Obter estatísticas dos cálculos realizados"""
    estatisticas = services.DistanceCalculatorService.obter_estatisticas(db)
    return estatisticas

@app.delete("/calculos/{calculo_id}")
def deletar_calculo(calculo_id: int, db: Session = Depends(get_db)):
    """Deletar cálculo do histórico"""
    calculo = db.query(models.CalculoDistancia).filter(models.CalculoDistancia.id == calculo_id).first()
    
    if not calculo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Cálculo não encontrado"
        )
    
    db.delete(calculo)
    db.commit()
    
    return {"message": "Cálculo deletado com sucesso"}

@app.get("/health")
def health_check():
    """Verificação de saúde da API"""
    return {"status": "healthy", "service": "distance-calculator-api"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)

