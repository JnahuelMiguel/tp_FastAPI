from pydantic import BaseModel
from typing import Optional

#REQUEST (lo que envia el cliente)
class UsuarioCreateRequest(BaseModel):
    nombre: Optional[str] = None
    email:  str

class AlumnoCreateRequest(BaseModel):
    carrera: Optional[str] = None
    usuario_id: int

#RESPONSE (lo que devuelve la API)
class UsuarioResponse(BaseModel):
    id: int
    nombre: Optional[str]
    email: str

    model_config = {"from_attributes": True}      #orm_mode no funciona en la nueva version de Pydantic

class AlumnoResponse(BaseModel):
    id: int
    carrera: Optional[str]
    usuario: UsuarioResponse

    model_config = {"from_attributes": True} 