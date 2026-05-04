from sqlalchemy import Column, Integer, String, Date, Text, ForeignKey
from app.core.database import Base

class Paramentros(Base):
    __tablename__ = "pwparametros"

    codparametro = Column(Integer, primary_key=True, index=True)

    nome_parametro = Column(String(255), nullable=False)
    valor = Column(String(255), nullable=False)
    status = Column(String(1), default="A", nullable=False)
    data_criacao = Column(Date, nullable=False)
    data_alteracao = Column(Date, nullable=True)

class ParametrosLog(Base):
    __tablename__ = "pwparametroslog"

    codlogparametro = Column(Integer, primary_key=True, index=True)

    codparametro = Column(Integer, ForeignKey("pwparametros.codparametro"))
    valor_ant = Column(String(255), nullable=True)
    valor_new = Column(String(255), nullable=True)
    status_ant = Column(String(1), nullable=True)
    status_new = Column(String(1), nullable=True)
    data_alteracao = Column(Date)
    codusuario_alteracao = Column(Integer)