from collections.abc import Callable, Iterator
from pathlib import Path

import pytest
from alembic import command
from alembic.config import Config as ConfigAlembic
from fastapi import FastAPI
from fastapi.testclient import TestClient
from testcontainers.community.postgres import PostgresContainer

from testefabrica.app import criar_app
from testefabrica.config import Config
from testefabrica.seguranca import criar_token

RAIZ = Path(__file__).resolve().parent.parent
ClienteDe = Callable[[str], TestClient]


@pytest.fixture(scope="session")
def config() -> Iterator[Config]:
    """Um PostgreSQL de verdade, em contêiner, com as migrações aplicadas."""
    with PostgresContainer("postgres:18-alpine", driver="psycopg") as banco:
        url = banco.get_connection_url()
        alembic = ConfigAlembic(RAIZ / "alembic.ini")
        alembic.attributes["banco_url"] = url
        command.upgrade(alembic, "head")
        command.check(alembic)  # falha se uma tabela mudou sem migração
        yield Config(banco_url=url, jwt_segredo="segredo-usado-somente-nos-testes")


@pytest.fixture(scope="session")
def app(config: Config) -> FastAPI:
    return criar_app(config)


@pytest.fixture
def cliente_de(app: FastAPI, config: Config) -> ClienteDe:
    def criar(usuario: str) -> TestClient:
        token = criar_token(usuario, config.jwt_segredo)
        return TestClient(app, headers={"Authorization": f"Bearer {token}"})

    return criar
