from sqlalchemy import Column, Integer, String, Date, Text
from app.core.database import Base

class Paramentros(Base):
    __tablename__ = "pwparametros"

    codparametro = Column(Integer, primary_key=True, index=True)

    nome_parametro = Column(String(255), nullable=False)
    valor = Column(String(255))
    data_criacao = Column(Date)
    data_alteracao = Column(Date, nullable=True)