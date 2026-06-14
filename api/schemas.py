from pydantic import BaseModel

class PredictionResponse(BaseModel):
    prediccion: int
    probabilidad: float
    riesgo: str
    descripcion: str
    recomendacion: str
    modelo_version: str
    autor: str