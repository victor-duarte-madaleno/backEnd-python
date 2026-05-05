from sqlalchemy.orm import Session
from fastapi import APIRouter, Depends

from . import schemas, services
from app.core.database import get_db

router = APIRouter(prefix="/usuarios", tags=["Rota para os usuários do sistema"])

@router.get("/listar", summary="Rota para buscar todos os usuários", description="Rota retorna uma listagem com todos os usuários do sistema, no parametros precisa passar a paginação.")
def listar_usuario(page: int = 1, per_page: int = 10, db: Session = Depends(get_db)):
    return services.getUsers_paginate(db, page, per_page)

@router.get("/buscar/{codusuario}", summary="Rota para buscar um usuário expecífico", description="Nesta rota passa o código do usuário no parâmetro do sistema e retorna as informações do usuário")
def buscar_usuario(codusuario: int, db: Session = Depends(get_db)):
    return services.get_user_by_id(db, codusuario)

@router.post("/cadastrar", summary="Rota para cadastrar um novo usuário")
def cadastrar_usuario(dados: schemas.UsuarioCreate, db: Session = Depends(get_db)):
    return services.create_user(db, dados)

@router.put("atualizar/{codusuario}", summary="Rota para atualizar o cadastro do usuário")
def atualizar_usuario(codusuario: int, dados: schemas.UsuarioUpdate, db: Session = Depends(get_db)):
    return services.update_user(db, codusuario, dados)