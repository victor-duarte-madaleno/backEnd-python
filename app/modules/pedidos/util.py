from sqlalchemy.orm import Session
from fastapi import HTTPException
from datetime import datetime

from . import schemas, models
from app.modules.products import models as produto_models

def buscar_preco_tabela_produto(db: Session, codproduto: int):
    produto_db = db.query(produto_models.Produto).filter(produto_models.Produto.codproduto == codproduto).first()

    if not produto_db:
        raise HTTPException(status_code=404, detail=f"Produto {codproduto} não encontrado.")
    
    preco_db = db.query(produto_models.Preco).filter(produto_models.Preco.codpreco == produto_db.codpreco).first()

    if not preco_db:
        raise HTTPException(status_code=404, detail=f"Preço para o produto {codproduto} não encontrado.")
    
    return preco_db.preco_venda