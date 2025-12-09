
from __future__ import annotations

from datetime import datetime
from typing import Dict, List, Optional
from uuid import uuid4

from app.models.product import ProductCreate, ProductUpdate, ProductInDB


class ProductInsertionError(Exception):
    """Erro genérico para problemas de inserção de produto."""


class ProductNotFoundError(Exception):
    """Erro para quando o produto não é encontrado."""


class ProductRepository:
    """Repositório simples em memória para fins educativos.

    Em um cenário real, aqui seria feita a comunicação com o MongoDB
    utilizando um driver como o Motor.
    """

    def __init__(self) -> None:
        self._items: Dict[str, ProductInDB] = {}

    # -------------------- Helpers internos --------------------
    def _generate_id(self) -> str:
        return str(uuid4())

    # -------------------- Operações públicas --------------------
    def create(self, product_data: ProductCreate) -> ProductInDB:
        # Regra de negócio simples: não permitir nome duplicado
        if any(p.name == product_data.name for p in self._items.values()):
            raise ProductInsertionError("Já existe um produto com esse nome.")

        now = datetime.utcnow()
        product = ProductInDB(
            id=self._generate_id(),
            name=product_data.name,
            price=product_data.price,
            description=product_data.description,
            created_at=now,
            updated_at=now,
        )
        self._items[product.id] = product
        return product

    def list(
        self, *, min_price: Optional[float] = None, max_price: Optional[float] = None
    ) -> List[ProductInDB]:
        products = list(self._items.values())

        if min_price is not None:
            products = [p for p in products if p.price > min_price]
        if max_price is not None:
            products = [p for p in products if p.price < max_price]

        return products

    def get(self, product_id: str) -> ProductInDB:
        product = self._items.get(product_id)
        if not product:
            raise ProductNotFoundError("Produto não encontrado.")
        return product

    def update(self, product_id: str, data: ProductUpdate) -> ProductInDB:
        product = self._items.get(product_id)
        if not product:
            raise ProductNotFoundError("Produto não encontrado.")

        updated_data = product.dict()

        if data.name is not None:
            updated_data["name"] = data.name
        if data.price is not None:
            updated_data["price"] = data.price
        if data.description is not None:
            updated_data["description"] = data.description

        # Regra do desafio: updated_at sempre corresponde ao horário atual
        updated_data["updated_at"] = datetime.utcnow()

        updated_product = ProductInDB(**updated_data)
        self._items[product_id] = updated_product
        return updated_product

    def delete(self, product_id: str) -> None:
        if product_id not in self._items:
            raise ProductNotFoundError("Produto não encontrado.")
        del self._items[product_id]

    def clear(self) -> None:
        """Limpa o repositório (útil para testes)."""
        self._items.clear()
