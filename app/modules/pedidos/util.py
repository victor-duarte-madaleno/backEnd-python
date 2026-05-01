from sqlalchemy.orm import Session
from fastapi import HTTPException
from datetime import datetime

from . import schemas, models
from app.modules.products import models as produto_models

def buscar_preco_tabela_produto(db: Session, codproduto: int):
    produto_db = db.query(produto_models.Produto).filter(produto_models.Produto.codproduto == codproduto).first()

    if not produto_db:
        return {
            "status": 404,
            "message": "Produto não encontrado",
            "success": False
        }
    
    preco_db = db.query(produto_models.Preco).filter(produto_models.Preco.codpreco == produto_db.codpreco)

    if not preco_db:
        return {
            "status": 404,
            "message": "Preço do produto não encontrado",
            "success": False
        }
    
    preco_tabela = preco_db.preco_venda

    return preco_tabela