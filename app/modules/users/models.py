from sqlalchemy import Column, String, Integer, Date, Text, ForeignKey
from app.core.database import Base

class Usuario(Base):
    __tablename__ = 'pwusuarios'

    codusuario = Column(Integer, primary_key=True, index=True)

    nome = Column(String(255), nullable=False)
    email = Column(String(255), nullable=False, unique=True, index=True)
    usuario = Column(String(255), nullable=False, unique=True, index=True)
    senha = Column(String(255), nullable=False)
    data_criacao = Column(Date, nullable=False)
    bloqueio = Column(String(1), nullable=False, default="N")
    motivo_bloqueio = Column(Text, nullable=True)
    data_bloqueio = Column(Date, nullable=True)

    codempregado = Column(Integer, ForeignKey("pwempregado.codempregado"))

class UsuarioLog(Base):
    "1"