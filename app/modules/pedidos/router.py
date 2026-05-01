from sqlalchemy.orm import Session
from fastapi import APIRouter, Depends, HTTPException, status

from . import schemas, services
from app.core.database import get_db

router = APIRouter(prefix="/pedidos", tags=["Rotas para os pedidos"])

@router.post("/lancar", summary="Rota para lançar pedidos no sistema", description="Rota feita para realizar o lançamento de pedidos no sistema conforme as regras de negócio propostas pela empresa.")
def lancar_pedido(dados: schemas.PedidoCreate, db: Session = Depends(get_db)):
    return services.create_pedido(db=db, pedido=dados)