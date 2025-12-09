
from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse

from app.models.product import ProductCreate, ProductUpdate, ProductOut
from app.repositories.products import (
    ProductRepository,
    ProductInsertionError,
    ProductNotFoundError,
)

app = FastAPI(
    title="Store API - Desafio DIO",
    version="1.0.0",
    description=(
        "API de exemplo para o desafio Store API da DIO, "
        "implementada com FastAPI e TDD (com repositório em memória)."
    ),
)

repo = ProductRepository()


@app.post("/products", response_model=ProductOut, status_code=201)
async def create_product(product: ProductCreate):
    """Cria um novo produto.

    Regra do desafio:
    - Caso ocorra um erro de inserção, a exceção é mapeada e uma mensagem
      amigável é retornada ao cliente.
    """
    try:
        created = repo.create(product)
        return created
    except ProductInsertionError as exc:
        # Mapeando a exceção de inserção para uma resposta HTTP amigável
        raise HTTPException(
            status_code=500,
            detail=str(exc),
        )


@app.get("/products", response_model=list[ProductOut])
async def list_products(min_price: float | None = None, max_price: float | None = None):
    """Lista produtos, com possibilidade de filtro por preço.

    Quando `min_price` e `max_price` são informados, aplica o filtro:
    price > min_price and price < max_price
    """
    products = repo.list(min_price=min_price, max_price=max_price)
    return products


@app.get("/products/{product_id}", response_model=ProductOut)
async def get_product(product_id: str):
    try:
        return repo.get(product_id)
    except ProductNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc))


@app.patch("/products/{product_id}", response_model=ProductOut)
async def patch_product(product_id: str, data: ProductUpdate):
    """Atualiza parcialmente um produto.

    Regras do desafio:
    - Se o produto não for encontrado, deve retornar 404 com mensagem amigável.
    - Ao alterar um dado, o updated_at sempre é atualizado para o horário atual.
    """
    try:
        updated = repo.update(product_id, data)
        return updated
    except ProductNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc))


@app.delete("/products/{product_id}", status_code=204)
async def delete_product(product_id: str):
    try:
        repo.delete(product_id)
        return JSONResponse(status_code=204, content=None)
    except ProductNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc))
