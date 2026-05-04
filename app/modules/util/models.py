from sqlalchemy import Column, Integer, String, Date, Text, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from app.core.database import Base

class Endereco(Base):
    __tablename__ = "pwendereco"

    codendereco = Column(Integer, primary_key=True, index=True)

    logradouro = Column(String(255), nullable=False)
    numero = Column(String(20))
    cep = Column(String(10), nullable=False)
    bairro = Column(String(100), nullable=False)
    cidade = Column(String(100), nullable=False)
    uf = Column(String(2), nullable=False)
    pais = Column(String(2), nullable=False)

class Contato(Base):
    __tablename__ = "pwcontato"

    codcontato = Column(Integer, primary_key=True, index=True)
    telefone = Column(String(15), nullable=False)
    celular = Column(String(15), nullable=False)
    email = Column(String(100), nullable=False)
    email2 = Column(String(100), nullable=True)

class LogAlteracao(Base):
    __tablename__ = "pwlogalteracaodados"

    codlog = Column(Integer, primary_key=True, index=True)
    data = Column(Date, nullable=False)
    codfunc = Column(Integer, nullable=False)
    codigo_alter = Column(Integer, nullable=False)
    tabela = Column(String(100), nullable=False)
    coluna = Column(String(100), nullable=False)
    valor_ant = Column(String(255))
    valor_new = Column(String(255))
    obs = Column(String(255))