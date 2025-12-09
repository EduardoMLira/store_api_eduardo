
import time
from datetime import datetime

import pytest
from fastapi.testclient import TestClient

from app.main import app, repo
from app.models.product import ProductCreate


client = TestClient(app)


@pytest.fixture(autouse=True)
def clear_repo():
    # Limpa o repositório antes de cada teste
    repo.clear()
    yield
    repo.clear()


def test_create_product_success():
    payload = {
        "name": "Notebook Gamer",
        "price": 7500.0,
        "description": "Notebook com placa de vídeo dedicada.",
    }

    response = client.post("/products", json=payload)
    assert response.status_code == 201
    data = response.json()

    assert data["id"]
    assert data["name"] == payload["name"]
    assert data["price"] == pytest.approx(payload["price"])
    assert data["created_at"]
    assert data["updated_at"]


def test_create_product_duplicate_name_returns_500():
    payload = {
        "name": "Monitor 27",
        "price": 1600.0,
        "description": "Monitor 27 polegadas 144Hz",
    }

    # Primeiro cadastro
    resp1 = client.post("/products", json=payload)
    assert resp1.status_code == 201

    # Segundo cadastro com o mesmo nome deve falhar
    resp2 = client.post("/products", json=payload)
    assert resp2.status_code == 500
    assert "Já existe um produto com esse nome" in resp2.json()["detail"]


def test_filters_price_between_5000_and_8000():
    # Produtos variados
    products = [
        {"name": "Produto A", "price": 4000.0},
        {"name": "Produto B", "price": 6000.0},
        {"name": "Produto C", "price": 9000.0},
        {"name": "Produto D", "price": 7000.0},
    ]

    for p in products:
        payload = {"name": p["name"], "price": p["price"], "description": None}
        resp = client.post("/products", json=payload)
        assert resp.status_code == 201

    # Filtro do desafio
    resp = client.get("/products?min_price=5000&max_price=8000")
    assert resp.status_code == 200
    data = resp.json()

    # Devem entrar apenas B (6000) e D (7000)
    names = {p["name"] for p in data}
    assert names == {"Produto B", "Produto D"}


def test_patch_product_not_found_returns_404():
    resp = client.patch("/products/nao-existe", json={"name": "Novo nome"})
    assert resp.status_code == 404
    assert "Produto não encontrado" in resp.json()["detail"]


def test_patch_updates_updated_at_with_current_time():
    # Cria produto
    payload = {
        "name": "Mouse Gamer",
        "price": 250.0,
        "description": "Mouse com RGB",
    }
    resp_create = client.post("/products", json=payload)
    assert resp_create.status_code == 201
    product = resp_create.json()
    product_id = product["id"]
    old_updated_at = product["updated_at"]

    time.sleep(0.5)  # garante diferença perceptível no timestamp

    # Atualiza apenas o preço
    resp_patch = client.patch(
        f"/products/{product_id}", json={"price": 300.0}
    )
    assert resp_patch.status_code == 200
    updated = resp_patch.json()

    assert updated["price"] == pytest.approx(300.0)
    assert updated["updated_at"] != old_updated_at
