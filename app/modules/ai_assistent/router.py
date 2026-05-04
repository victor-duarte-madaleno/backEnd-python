from fastapi import APIRouter
from . import services, schemas

router = APIRouter(prefix="/consulta-ia", tags=["Consulta com Inteligência Artificial"])

@router.post("/perguntar", response_model=schemas.RespostaResponse, summary="Rota para perguntar sobre o sistema", description="Faça uma pergunta sobre qualquer coisa sobre o sistema que o assistente irá responder com base nos dados tudo isso com IA.")
def perguntar(pergunta: schemas.PerguntaRequest):

    resposta = services.ia_service.perguntar(pergunta.pergunta)

    return {"resposta": resposta}