from sqlalchemy import Column, Integer, String, Date, Text, Numeric, ForeignKey
from sqlalchemy.orm import relationship
from app.core.database import Base

class Empregado(Base):
    __tablename__ = 'pwempregado'

    codempregado = Column(Integer, primary_key=True, index=True)

    empregado = Column(String(255), nullable=False)
    cpf = Column(String(14), unique=True, nullable=False)
    rg = Column(String(20), unique=True, nullable=False)
    data_nascimento = Column(Date, nullable=False)
    data_admissao = Column(Date, nullable=False)
    data_demissao = Column(Date, nullable=True)
    email_corporativo = Column(String(255), nullable=False)
    obs = Column(Text)
    bloqueio = Column(String(1), default='N', nullable=False)
    motivo_bloq = Column(String(255), nullable=False)
    cargo = Column(String(100), nullable=False)
    salario = Column(Numeric(12,2), nullable=False)

    codsetor = Column(Integer, ForeignKey("pwsetor.codsetor"))
    codendereco = Column(Integer, ForeignKey("pwendereco.codendereco"))
    codtelefone = Column(Integer, ForeignKey("pwcontato.codcontato"))