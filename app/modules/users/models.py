from sqlalchemy import Column, String, Integer, Date, Text, ForeignKey, DateTime
from app.core.database import Base

class Usuario(Base):
    __tablename__ = 'pwusuarios'

    codusuario = Column(Integer, primary_key=True, index=True)

    nome = Column(String(255), nullable=False)
    email = Column(String(255), nullable=False, unique=True, index=True)
    usuario = Column(String(255), nullable=False, unique=True, index=True)
    senha_hash = Column(String(255), nullable=False)

    data_criacao = Column(DateTime, nullable=False)
    data_alteracao = Column(DateTime, nullable=False)
    ativo = Column(String(1), default="S")
    obs = Column(Text)

    ultimo_login = Column(DateTime, nullable=True)
    ultimo_ip = Column(String(45), nullable=True)

    tentativas_login = Column(Integer, nullable=False, default=0)
    bloqueio_temporario = Column(String(1), nullable=False, default="N")

    token_reset_senha = Column(String(255), nullable=True)
    token_expiracao = Column(DateTime, nullable=True)

    token_version = Column(Integer, default=0)

    codempregado = Column(Integer, ForeignKey("pwempregado.codempregado"))

class UsuarioLog(Base):
    __tablename__ = "pwusuarioslog"

    codlogusuario = Column(Integer, primary_key=True, index=True)
    codusuario = Column(Integer, nullable=False)
    operacao = Column(String(20), nullable=False)
    campo = Column(String(255), nullable=False)
    valor_old = Column(String(255), nullable=False)
    valor_new = Column(String(255), nullable=False)
    data = Column(DateTime, nullable=False)
    obs = Column(Text)