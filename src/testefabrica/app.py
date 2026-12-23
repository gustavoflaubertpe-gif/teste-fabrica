import logging
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from http import HTTPStatus

from fastapi import Depends, FastAPI, Request, Response
from sqlalchemy import text
from sqlalchemy.exc import OperationalError

from .banco import criar_motor
from .config import Config
from .erros import registrar_erros
from .pedidos.rotas import rotas as rotas_pedidos
from .seguranca import usuario_atual


def criar_app(config: Config | None = None) -> FastAPI:
    config = config or Config()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s %(message)s")
    motor = criar_motor(config.banco_url)

    @asynccontextmanager
    async def ciclo(_: FastAPI) -> AsyncIterator[None]:
        yield
        motor.dispose()

    app = FastAPI(title="TesteFabrica", lifespan=ciclo)
    app.state.config = config
    app.state.motor = motor
    registrar_erros(app)

    # Rota de produto entra aqui, com login exigido no grupo. Rota pública é declarada fora, como /saude.
    app.include_router(rotas_pedidos, dependencies=[Depends(usuario_atual)])

    @app.get("/saude", include_in_schema=False)
    def saude(request: Request) -> Response:
        try:
            with request.app.state.motor.connect() as conexao:
                conexao.execute(text("select 1"))
        except OperationalError:
            return Response("banco indisponível", HTTPStatus.SERVICE_UNAVAILABLE)
        return Response("ok")

    return app
