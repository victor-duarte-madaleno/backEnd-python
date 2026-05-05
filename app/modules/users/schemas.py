from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional

class UsuarioCreate(BaseModel):
    nome: str = Field(..., max_length=255)
    email: EmailStr = Field(None, max_length=255)
    usuario: str = Field(..., max_length=255)
    senha_hash: str = Field(..., max_length=72, description="A senha deve ter no máximo 72 caracteres.")
    data_criacao: datetime
    ativo: str = Field(default="S", min_length=1, max_length=1)
    obs: Optional[str]
    codempregado: int

class UsuarioUpdate(BaseModel):
    nome: str = Field(..., max_length=255)
    email: EmailStr = Field(None, max_length=255)
    usuario: str = Field(..., max_length=255)
    senha_hash: str = Field(..., max_length=72, description="A senha deve ter no máximo 72 caracteres.")
    data_alteracao: datetime
    ativo: str = Field(default="S", min_length=1, max_length=1)
    obs: Optional[str]
    codempregado: int
    motivo: str

class UsuarioLogar(BaseModel):
    usuario: str = Field(..., max_length=255)
    senha: str = Field(..., max_length=255)