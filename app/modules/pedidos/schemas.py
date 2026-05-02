from pydantic import BaseModel, EmailStr, Field, constr
from datetime import date 
from typing import Optional, List
from decimal import Decimal


class PedidoItemCreate(BaseModel):
    #Campos PWPEDIDOI
    codproduto: int
    quantidade: Decimal = Field(0, gt=0)
    valor_venda: Decimal = Field(0, gt=0)
    perc_desconto: Decimal = Field(0, gt=0)


class PedidoCreate(BaseModel):
    #Campos PWPEDIDOC
    codcliente: int
    codcobranca: int
    codplano: int
    codvendedor: int
    status: str = constr(min_length=1, max_length=1)
    obs: Optional[str] = Field(None, max_length=255)

    itens: List[PedidoItemCreate]