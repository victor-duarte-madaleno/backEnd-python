from pydantic import BaseModel, Field
from datetime import date
from typing import Optional

class ParametrosCreate(BaseModel):
    nome_parametro: str = Field(..., max_length=255)
    valor: str = Field(..., max_length=255)
    status: str = Field(default="A", min_length=1, max_length=1)

class ParametrosUpdate(BaseModel):
    valor: Optional[str] = Field(..., max_length=255)
    status: Optional[str] = Field(default="A", min_length=1, max_length=1)
    codusuario_alteracao: int