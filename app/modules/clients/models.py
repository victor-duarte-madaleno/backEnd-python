from sqlalchemy import Column, Integer, String, Date, Text, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from app.core.database import Base

class Cliente(Base): 
    __tablename__ = "pwcliente"

    codcliente = Column(Integer, primary_key = True, index=True)

    cliente = Column(String(255), nullable=False)
    fantasia = Column(String(255))
    dtcadastro = Column(Date, nullable=False)
    tipopessoa = Column(String(1), nullable=False) #Opções F => Fisica e J => Juridica
    obs = Column(Text)
    bloqueio = Column(String(1), nullable=False, default='N')
    motivo_bloq = Column(String(255), nullable=False)

    pessoa_fisica = relationship("ClienteFisico")
    pessoa_juridica = relationship("ClienteJuridico")

    codendereco = Column(Integer, ForeignKey("pwendereco.codendereco"))
    codtelefone = Column(Integer, ForeignKey("pwcontato.codcontato"))

class ClienteFisico(Base):
    __tablename__ = "pwclientefisico"

    codcliente_fisico = Column(Integer, ForeignKey("pwcliente.codcliente"), primary_key=True)

    cpf = Column(String(14), nullable=False)
    rg = Column(String(20), nullable=False)
    dt_nascimento = Column(Date, nullable=False)

class ClienteJuridico(Base):
    __tablename__ = "pwclientejuridico"

    codcliente_juridico = Column(Integer, ForeignKey("pwcliente.codcliente"), primary_key=True)

    cnpj = Column(String(20), nullable=False)
    ie = Column(String(20), nullable=False) #Inscrição Estadual
    dtabertura = Column(Date, nullable=False)