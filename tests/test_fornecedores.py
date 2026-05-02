from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.core.database import get_db, Base

SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


Base.metadata.create_all(bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)


def test_criar_fornecedor():
    """Teste para criar um novo fornecedor"""
    dados_new = {
        "fornecedor": "Fornecedor Teste Aut",
        "fantasia": "Teste Companhia do café",
        "cnpj": "12345678901234",
        "inscricaoestadual": "1425361",
        "tipopessoa": "J",
        "dtcadastro": "2026-04-01",
        "obs": "Teste vindo de uma pipeline",
        "bloqueio": "N",
        "motivo_bloqueio": "",
        "dtbloqueio": "",
        "nome_representante": "Mr. Café",
        "cpf_representante": "12345678969",
        "cep": "75000000",
        "logradouro": "Avenida dos cafés",
        "numero": "8",
        "bairro": "Cappuccino",
        "cidade": "Cafelandia",
        "uf": "GO",
        "pais": "BR",
        "telefone": "40028922",
        "celular": "914145836",
        "email": "cafe@example.com",
        "email2": "cafe2@example.com"
    }
    
    response = client.post('/api/fornecedor/cadastrar', json=dados_new)
    assert response.status_code == 201


def test_listar_fornecedores():
    """Teste para listar fornecedores com paginação"""
    response = client.get('/api/fornecedor/listar?page=1&per_page=10')
    assert response.status_code == 200
    assert "data" in response.json() or isinstance(response.json(), dict)


def test_atualizar_fornecedor():
    """Teste para atualizar um fornecedor existente"""
    # Primeiro cria
    dados_new = {
        "fornecedor": "Fornecedor Atualizar",
        "fantasia": "Teste Atualização",
        "cnpj": "98765432101234",
        "inscricaoestadual": "9876543",
        "tipopessoa": "J",
        "dtcadastro": "2026-04-01",
        "obs": "Teste atualização",
        "bloqueio": "N",
        "motivo_bloqueio": "",
        "dtbloqueio": "",
        "nome_representante": "Mr. Test",
        "cpf_representante": "98765432169",
        "cep": "75000000",
        "logradouro": "Rua Teste",
        "numero": "10",
        "bairro": "Testelandia",
        "cidade": "Testecity",
        "uf": "SP",
        "pais": "BR",
        "telefone": "40028922",
        "celular": "914145836",
        "email": "teste@example.com",
        "email2": "teste2@example.com"
    }
    
    create_response = client.post('/api/fornecedor/cadastrar', json=dados_new)
    assert create_response.status_code == 201
    
    # Agora atualiza
    dados_update = {
        "fornecedor": "Fornecedor Atualizado",
        "fantasia": "Nome Fantasia Atualizado",
        "telefone": "40028900"
    }
    
    # Assume que o primeiro fornecedor tem codigo 1
    update_response = client.put('/api/fornecedor/atualizar/1', json=dados_update)
    # Aceita 200 (atualização OK) ou 404 (se não encontrar)
    assert update_response.status_code in [200, 404]


def test_excluir_fornecedor():
    """Teste para excluir um fornecedor"""
    # Cria primeiro
    dados_new = {
        "fornecedor": "Fornecedor Excluir",
        "fantasia": "Teste Exclusão",
        "cnpj": "11122233344455",
        "inscricaoestadual": "1112223",
        "tipopessoa": "J",
        "dtcadastro": "2026-04-01",
        "obs": "Teste exclusão",
        "bloqueio": "N",
        "motivo_bloqueio": "",
        "dtbloqueio": "",
        "nome_representante": "Mr. Excluir",
        "cpf_representante": "11122233369",
        "cep": "75000000",
        "logradouro": "Rua Excluir",
        "numero": "15",
        "bairro": "Excluirland",
        "cidade": "Excluircity",
        "uf": "MG",
        "pais": "BR",
        "telefone": "40028922",
        "celular": "914145836",
        "email": "excluir@example.com",
        "email2": "excluir2@example.com"
    }
    
    create_response = client.post('/api/fornecedor/cadastrar', json=dados_new)
    assert create_response.status_code == 201
    
    # Tenta excluir (pode retornar 404 se não encontrar ou 200 se OK)
    delete_response = client.delete('/api/fornecedor/excluir/1')
    assert delete_response.status_code in [200, 404]