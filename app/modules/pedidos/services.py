from sqlalchemy.orm import Session
from fastapi import HTTPException
from datetime import datetime

from app.modules.util import schemas, models as model_util
from . import schemas, models, util

def create_pedido(db: Session, pedido: schemas.PedidoCreate):
    try:
        quantidade_itens = sum(item.quantidade for item in pedido.itens)

        valor_total = sum(
            item.quantidade * item.valor_venda
            for item in pedido.itens
        )

        valor_desconto = 0
        for desc in pedido.itens:
            #perc_desconto = desc.perc_desconto
            preco_tabela = util.buscar_preco_tabela_produto(db, desc.codproduto)
            preco_venda = desc.valor_venda
            qtd = desc.quantidade

            valor = (preco_tabela - preco_venda) * qtd

            valor_desconto += valor

        new_pedido_cabecalho = models.PedidoCabecalho(
            data = datetime.now(),
            codcliente = pedido.codcliente,
            codcobranca = pedido.codcobranca,
            codplano = pedido.codplano,
            qtdprodutos = quantidade_itens,
            valor_total = valor_total,
            valor_desconto = valor_desconto,
            codvendedor = pedido.codvendedor,
            status = pedido.status,
            obs = pedido.obs
        )

        db.add(new_pedido_cabecalho)
        db.flush()
        
        for item in pedido.itens:
            preco_tabela_item = util.buscar_preco_tabela_produto(db, pedido.itens.codproduto)
            valor_desconto_unitario = preco_tabela_item - pedido.itens.valor_venda

            new_pedido_item = models.PedidoItens(
                codpedido = new_pedido_cabecalho.codpedido,
                data = new_pedido_cabecalho.data,
                codproduto = pedido.itens.codproduto,
                quantidade = pedido.itens.quantidade,
                valor_tabela = preco_tabela_item,
                valor_venda = pedido.itens.valor_venda,
                desconto = pedido.itens.perc_desconto,
                valor_desconto = valor_desconto_unitario
            )

            db.add(new_pedido_item)
            db.flush()
        
        db.commit()
        db.refresh(new_pedido_item)

        return {
            "status": 201,
            "message": "Pedido lançado com sucesso",
            "success": True
        }
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Erro ao criar um novo pedido no sistema. ERRO => {str(e)}")