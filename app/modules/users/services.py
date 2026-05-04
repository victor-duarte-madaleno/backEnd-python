from sqlalchemy.orm import Session
from fastapi import HTTPException
from datetime import datetime

from . import schemas, models 
from app.core.security import gerar_hash_senha

def create_user(db: Session, dados: schemas.UsuarioCreate):
    try:
        senha_hashed = gerar_hash_senha(dados.senha_hash)

        new_user = models.Usuario(
            nome = dados.nome,
            email = dados.email,
            usuario = dados.usuario,
            senha_hash = senha_hashed,
            data_criacao = datetime.now(),
            ativo = dados.ativo,
            obs = dados.obs,
            codempregado = dados.codempregado
        )

        db.add(new_user)
        db.flush()
        db.commit()

        db.refresh(new_user)

        return {
            "status": 201,
            "message": "Usuário criado com sucesso.",
            "data": new_user
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Não foi possível criar o usuário no sistema. ERRO => {str(e)}")

def getUsers_paginate(db: Session, page: int = 1, per_page: int = 10):
    offset = (page - 1) * per_page
    total_users = db.query(models.Usuario).count

    users_db = db.query(models.Usuario).offset(offset).limit(per_page).all()

    return {
        "status": 201,
        "usuarios": users_db,
        "total": total_users,
        "page": page,
        "per_page": per_page 
    }

def get_user_by_id(db: Session, codusuario: int):
    users_db = db.query(models.Usuario).filter(models.Usuario.codusuario == codusuario).first()

    if not users_db:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")

    return {
        "status": 200,
        "message": "Usuário encontrado com sucesso",
        "data": users_db
    }