from sqlalchemy.orm import Session
from fastapi import APIRouter, Depends, HTTPException, status

from . import schemas, services
from app.core.database import get_db

router = APIRouter(prefix="/parametros", tags=["Rotas de Parâmetros"])

@router.get("/buscar/{codparametro}", summary="Rota para obter um parâmetro", description="Rota para obter todos os dados cadastrais do parâmetro no sistema")
def buscar_parametro(codparametro: int, db: Session = Depends(get_db)):
    return services.get_parametro_by_id(db=db, codparametro=codparametro)

@router.get("/listar", summary="Rota para listar os parâmetros cadastrados")
def listar_parametros(page: int = 1, per_page: int = 10, db: Session = Depends(get_db)):
    return services.getParametro_paginate(db=db, page=page, per_page=per_page)

@router.put("/atualizar/{codparametro}", summary="Rota para o usuário atualizar um parâmetro do sistema")
def atualizar_parametro(codparametro: int, dados: schemas.ParametrosUpdate, db: Session = Depends(get_db)):
    return services.update_parametro(db=db, codparametro=codparametro, dados=dados)