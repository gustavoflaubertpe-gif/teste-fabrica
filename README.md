# TesteFabrica

[O que o sistema faz, em duas frases.]

## Rodar

Precisa do [uv](https://docs.astral.sh/uv/getting-started/installation/), que baixa o Python certo, e do Docker.

```
docker run -d --name testefabrica-banco -p 5432:5432 -e POSTGRES_PASSWORD=desenvolvimento -e POSTGRES_DB=testefabrica postgres:18-alpine
uv sync
cp .env.example .env
uv run alembic upgrade head
uv run uvicorn testefabrica.app:criar_app --factory --reload
```

O `.env` é só do ambiente local e não entra no git. A documentação das rotas abre em `http://localhost:8000/docs`. Para chamá-las, crie um token e envie em `Authorization: Bearer TOKEN`:

```
uv run python -m testefabrica.token_dev ana
```

## Testar

```
uv run ruff check .
uv run ruff format --check .
uv run mypy
uv run pytest
```

Os testes da API sobem um PostgreSQL próprio no Docker.

## Mudar o banco

Altere `tabelas.py`, crie a migração, leia o que foi gerado e aplique:

```
uv run alembic revision --autogenerate -m "o que mudou"
uv run alembic upgrade head
```

## Exemplo incluído

`pedidos` mostra o padrão de ponta a ponta: regra, caso de uso, banco, rota e testes. Use como modelo e apague quando tiver o primeiro assunto real.
