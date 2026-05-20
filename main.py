from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List
import models
import schemas
from database import SessionLocal, engine

app = FastAPI()

models.Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/restaurantes/", response_model=schemas.RestauranteResponse)
def criar_restaurante(restaurante: schemas.RestauranteCreate, db: Session = Depends(get_db)):
    db_restaurante = models.Restaurante(**restaurante.model_dump())
    db.add(db_restaurante)
    db.commit()
    db.refresh(db_restaurante)
    return db_restaurante

@app.get("/restaurantes/", response_model=List[schemas.RestauranteResponse])
def listar_restaurantes(db: Session = Depends(get_db)):
    restaurantes = db.query(models.Restaurante).all()
    return restaurantes

@app.get("/restaurantes/{restaurante_id}", response_model=schemas.RestauranteResponse)
def obter_restaurante(restaurante_id: int, db: Session = Depends(get_db)):
    restaurante = db.query(models.Restaurante).filter(models.Restaurante.id == restaurante_id).first()
    if not restaurante:
        raise HTTPException(status_code=404, detail="Restaurante não encontrado")
    return restaurante

@app.put("/restaurantes/{restaurante_id}", response_model=schemas.RestauranteResponse)
def atualizar_estado_restaurante(restaurante_id: int, estado: bool, db: Session = Depends(get_db)):
    restaurante = db.query(models.Restaurante).filter(models.Restaurante.id == restaurante_id).first()
    if not restaurante:
        raise HTTPException(status_code=404, detail="Restaurante não encontrado")
    restaurante.estado = estado
    db.commit()
    db.refresh(restaurante)
    return restaurante

@app.delete("/restaurantes/{restaurante_id}")
def deletar_restaurante(restaurante_id: int, db: Session = Depends(get_db)):
    restaurante = db.query(models.Restaurante).filter(models.Restaurante.id == restaurante_id).first()
    if not restaurante:
        raise HTTPException(status_code=404, detail="Restaurante não encontrado")
    db.delete(restaurante)
    db.commit()
    return {"detail": "Restaurante deletado com sucesso"}