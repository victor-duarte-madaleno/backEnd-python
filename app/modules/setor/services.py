from sqlalchemy.orm import Session
from fastapi import HTTPException
from datetime import datetime

from . import schemas, models 

def sector_to_dict(sector):
    """Converte objeto Sector SQLAlchemy para dicionário"""
    return {
        "codsetor": sector.codsetor,
        "setor": sector.setor,
        "status": sector.status,
        "dtcadastro": sector.dtcadastro.isoformat() if sector.dtcadastro else None
    }

def create_sector(db: Session, dados: schemas.SetorCreate):
    try:
        new_setor = models.Sector(
            setor = dados.setor,
            status = dados.status,
            dtcadastro = datetime.now()
        )

        db.add(new_setor)
        db.flush()
        db.commit()

        db.refresh(new_setor)

        return {
            "status": 201,
            "message": "Setor cadastrado com sucesso",
            "data": sector_to_dict(new_setor)
        }

    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Erro ao cadastrar setor. ERRO => {str(e)}")
    
def getSector_paginate(db: Session, page: int = 1, per_page: int = 10):

    offset = (page - 1) * per_page
    total_setores = db.query(models.Sector).count()
    
    setores_db = db.query(models.Sector).offset(offset).limit(per_page).all()

    return {
        "status": 200,
        "message": "Listagem de setores cadastrados",
        "setor": [sector_to_dict(s) for s in setores_db], 
        "total": total_setores,
        "page": page,
        "per_page": per_page
    }

def get_sector_by_id(db: Session, codsetor: int):
    setor_db = db.query(models.Sector).filter(models.Sector.codsetor == codsetor).first()

    if not setor_db:
        raise HTTPException(status_code=404, detail="Setor não encontrado")
    
    return {
        "status": 200,
        "message": "Setor encontrado com sucesso.",
        "data": sector_to_dict(setor_db)
    }

def inativar_sector(db: Session, codsetor: int):

    setor_db = db.query(models.Sector).filter(models.Sector.codsetor == codsetor).first()

    if not setor_db:
        return {    
            "status": 404,
            "message": "Setor não encontrado",
            "success": False
        }
    
    try:
        setor_db.status = 'I'
        db.commit()
        db.refresh(setor_db)

        return {
            "status": 200,
            "message": "Setor inativado com sucesso",
            "data": sector_to_dict(setor_db)
        }
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Erro ao inativar o setor. ERRO => {str(e)}")

def delete_sector(db: Session, codsetor: int):
    try:
        sector = db.query(models.Sector).filter(models.Sector.codsetor == codsetor).first()

        if sector: 
            db.delete(sector)
            db.commit()
            return {
                "status": 204,
                "message": "Setor excluído com sucesso"
            }
        else: 
            return {
                "status": 404,
                "message": "Setor não encontrado"
            }

    except Exception as e:
        raise HTTPException(status_code=404, detail=f"Não foi possível excluir o setor. ERRO => {str(e)}")