from pydantic import BaseModel

class RestauranteBase(BaseModel):
    nome: str
    categoria: str
    estado: bool = False
    descricao: str

class RestauranteCreate(RestauranteBase):
    pass

class RestauranteResponse(RestauranteBase):
    id: int

    class Config:
        from_attributes = True