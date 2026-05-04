from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.modules.util import schemas, models as model_util
from . import schemas, models

from datetime import datetime

def create_parametro(db: Session, dados: schemas.ParametrosCreate):
    try: 
        new_parametro = models.Paramentros(
            nome_parametro = dados.nome_parametro,
            valor = dados.valor,
            status = dados.status,
            data_criacao = datetime.now()
        )

        db.add(new_parametro)
        db.flush()
        db.commit()

        return {
            "status": 201,
            "message": "Parametro criado com sucesso",
            "data": new_parametro
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao criar um novo parâmetro. ERRO => {str(e)}")
    
def getParametro_paginate(db: Session, page: int = 1, per_page: int = 10):
    offset = (page - 1) * per_page
    total_paramentros = db.query(models.Paramentros).count

    parametros_db = db.query(models.Paramentros).offset(offset).limit(per_page).all()

    if not parametros_db:
        raise HTTPException(status_code=404, detail="Parâmetros não encontrado")

    return {
        "status": 201,
        "parametros": parametros_db,
        "total": total_paramentros,
        "page": page,
        "per_page": per_page 
    }

def get_parametro_by_id(db: Session, codparametro: int):
    parametro_db = db.query(models.Paramentros).filter(models.Paramentros.codparametro == codparametro).first()

    if not parametro_db:
        raise HTTPException(status_code=404, detail="Parâmetro não encontrado")
    
    return {
        "status": 200,
        "message": "Parametro encontrado com sucesso",
        "data": parametro_db
    }

def update_parametro(db: Session, codparametro: int, dados: schemas.ParametrosUpdate):
    parametro_db = db.query(models.Paramentros).filter(models.Paramentros.codparametro == codparametro).first()

    if not parametro_db:
        raise HTTPException(status_code=404, detail="Parâmetro não encontrado")
    
    try: 
        if parametro_db.valor != dados.valor and parametro_db.status == dados.status:
            new_log_parametro = models.ParametrosLog(
                codparametro = parametro_db.codparametro,
                valor_ant = parametro_db.valor,
                valor_new = dados.valor,
                data_alteracao = datetime.now(),
                codusuario_alteracao = dados.codusuario_alteracao
            )
        elif parametro_db.status != dados.status and parametro_db.valor == dados.valor:
            new_log_parametro = models.ParametrosLog(
                codparametro = parametro_db.codparametro,
                status_ant = parametro_db.status,
                status_new = dados.status,
                data_alteracao = datetime.now(),
                codusuario_alteracao = dados.codusuario_alteracao
            )
        elif parametro_db.status != dados.status and parametro_db.valor != dados.valor:
            new_log_parametro = models.ParametrosLog(
                codparametro = parametro_db.codparametro,
                valor_ant = parametro_db.valor,
                valor_new = dados.valor,
                status_ant = parametro_db.status,
                status_new = dados.status,
                data_alteracao = datetime.now(),
                codusuario_alteracao = dados.codusuario_alteracao
            )

        db.add(new_log_parametro)
        db.flush()

        parametro_db.valor = dados.valor
        parametro_db.status = dados.status
        parametro_db.data_alteracao = datetime.now()

        db.commit()
        db.refresh(parametro_db)

        return {
            "status": 201,
            "message": "Parâmetro atualizado com sucesso.",
            "data": parametro_db
        }
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Não foi possível atualizar o parâmetro. ERRO => {str(e)}")

def delete_parametro(db: Session, codparametro: int):
    parametro_db = db.query(models.Paramentros).filter(models.Paramentros.codparametro == codparametro).first()

    if not parametro_db:
        raise HTTPException(status_code=404, detail="Parâmetro não encontrado")
    
    db.delete(parametro_db)
    db.commit()

    return {
        "status": 200,
        "message": "Parâmetro excluído com sucesso.",
        "success": True
    }