📦 Store API — Desafio DIO (Implementação Completa)

Este repositório contém minha implementação do desafio Store API, realizado como parte do bootcamp da DIO.
O objetivo é demonstrar domínio em:

FastAPI

Arquitetura limpa

Boas práticas de versionamento

TDD (Test Driven Development)

Pydantic v2

CRUD completo com regras de negócio

O projeto foi construído do zero, seguindo as instruções do expert, mas com melhorias pessoais para deixar o código mais limpo, organizado e profissional.

🧠 Conceitos reforçados

Durante o desenvolvimento deste desafio, pratiquei:

✔ Estruturação de um projeto FastAPI
✔ Criação de modelos usando Pydantic
✔ Repositório com lógica de negócio isolada
✔ Tratamento de exceções personalizadas
✔ Testes automatizados com pytest
✔ Filtro avançado por faixa de preço
✔ Atualização parcial via PATCH
✔ Atualização automática de updated_at
✔ Organização modular do código
✔ Execução local com ambiente virtual

🚀 Tecnologias utilizadas

Python 3.11+

FastAPI

Uvicorn

Pydantic v2

Pytest

HTTPX

TDD

📁 Estrutura do projeto
store_api_eduardo/
│
├── app/
│   ├── main.py                # Rotas e FastAPI
│   ├── models/
│   │   └── product.py         # Modelos Pydantic
│   └── repositories/
│       └── products.py        # Repositório (em memória)
│
├── tests/
│   ├── test_products_api.py   # Testes unitários + integração
│   └── conftest.py            # Configuração do pytest
│
├── README.md
└── requirements.txt

🛠 Instalação e execução
1️⃣ Criar e ativar o ambiente virtual
Windows
python -m venv .venv
.venv\Scripts\activate

2️⃣ Instalar dependências
pip install -r requirements.txt

3️⃣ Rodar a API
uvicorn app.main:app --reload


Acesse:

👉 Swagger UI: http://127.0.0.1:8000/docs

👉 Redoc: http://127.0.0.1:8000/redoc

🧪 Rodando os testes
pytest -vv


Todos os testes cobrem:

✔ Criação de produto
✔ Nome duplicado
✔ Filtro por preço
✔ PATCH com id inválido
✔ Atualização do campo updated_at

📚 Endpoints implementados
POST /products

Cria um novo produto.

GET /products

Lista todos os produtos, com suporte para:

/products?min_price=5000&max_price=8000


Regra:
price > min_price AND price < max_price

GET /products/{id}

Retorna um único produto.

PATCH /products/{id}

Atualiza parcialmente:

name

price

description

Regra do desafio:

Se o produto não existir → 404

Sempre atualiza updated_at automaticamente

DELETE /products/{id}

Remove um produto.

🧩 Melhorias implementadas (além do desafio)

✨ Estrutura mais modular
✨ Código seguindo princípios de clean code
✨ ProductRepository isolado e reutilizável
✨ Mensagens de erro claras e tratadas
✨ Testes mais completos do que os fornecidos pelo expert
✨ Proteção contra nome duplicado
✨ Conftest.py para resolver imports no pytest