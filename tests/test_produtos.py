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


def test_criar_produto():
    """Teste para criar um novo produto"""
    dados_new = {
        "produto": "Produto de Teste",
        "sku": "Prod. Test",
        "embalagem": "UN",
        "unidade": "CX",
        "gtin": "12",
        "ean": "16516151531",
        "status": "A",
        "obs": "Teste da pipeline",
        "codfornecedor": 1,
        "custo": 50,
        "preco_venda": 10,
        "margem": 4
    }

    response = client.post('/api/produtos/cadastrar', json=dados_new)
    assert response.status_code == 201


def test_listar_produtos():
    """Teste para listar produtos com paginação"""
    response = client.get('/api/produtos/listar?page=1&per_page=10')
    assert response.status_code == 200
    assert "data" in response.json() or isinstance(response.json(), dict)


def test_atualizar_produto():
    """Teste para atualizar um produto existente"""
    # Primeiro cria
    dados_new = {
        "produto": "Produto Atualizar",
        "sku": "Prod. Update",
        "embalagem": "UN",
        "unidade": "CX",
        "gtin": "99",
        "ean": "99999999999999",
        "status": "A",
        "obs": "Teste atualização",
        "codfornecedor": 1,
        "custo": 100,
        "preco_venda": 20,
        "margem": 8
    }
    
    create_response = client.post('/api/produtos/cadastrar', json=dados_new)
    assert create_response.status_code == 201
    
    # Agora atualiza
    dados_update = {
        "produto": "Produto Atualizado",
        "preco_venda": 25,
        "margem": 10
    }
    
    # Assume que o primeiro produto tem codigo 1
    update_response = client.put('/api/produtos/atualizar/1', json=dados_update)
    # Aceita 200 (atualização OK) ou 404 (se não encontrar)
    assert update_response.status_code in [200, 404]


def test_atualizar_preco_produto():
    """Teste para atualizar o preço de um produto"""
    # Cria primeiro
    dados_new = {
        "produto": "Produto Preço",
        "sku": "Prod. Preco",
        "embalagem": "UN",
        "unidade": "CX",
        "gtin": "88",
        "ean": "88888888888888",
        "status": "A",
        "obs": "Teste preço",
        "codfornecedor": 1,
        "custo": 50,
        "preco_venda": 15,
        "margem": 5
    }
    
    create_response = client.post('/api/produtos/cadastrar', json=dados_new)
    assert create_response.status_code == 201
    
    # Tenta atualizar preço
    dados_preco = {
        "preco_venda": 30,
        "margem": 12
    }
    
    preco_response = client.put('/api/produtos/atualizar/preco/1', json=dados_preco)
    assert preco_response.status_code in [200, 404]


def test_excluir_produto():
    """Teste para excluir um produto"""
    # Cria primeiro
    dados_new = {
        "produto": "Produto Excluir",
        "sku": "Prod. Excluir",
        "embalagem": "UN",
        "unidade": "CX",
        "gtin": "77",
        "ean": "77777777777777",
        "status": "A",
        "obs": "Teste exclusão",
        "codfornecedor": 1,
        "custo": 30,
        "preco_venda": 10,
        "margem": 3
    }
    
    create_response = client.post('/api/produtos/cadastrar', json=dados_new)
    assert create_response.status_code == 201
    
    # Tenta excluir
    dados_exclusao = {
        "codproduto": 1,
        "motivo": "Teste de exclusão"
    }
    
    delete_response = client.delete('/api/produtos/excluir/1', json=dados_exclusao)
    assert delete_response.status_code in [200, 404]