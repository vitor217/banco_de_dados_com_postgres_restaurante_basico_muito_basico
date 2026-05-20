from sqlalchemy import Column, Integer, String, Boolean
from database import Base

class Restaurante(Base):
    __tablename__ = "restaurantes"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String)
    categoria = Column(String)
    estado = Column(Boolean, default=False)
    descricao = Column(String)