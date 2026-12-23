from http import HTTPStatus

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException


class ErroDeNegocio(Exception):
    """Erro esperado, com código estável que o cliente pode tratar."""

    codigo = "erro"
    status = HTTPStatus.UNPROCESSABLE_ENTITY
    mensagem = "Não foi possível concluir."


class NaoEncontrado(ErroDeNegocio):
    codigo = "nao_encontrado"
    status = HTTPStatus.NOT_FOUND
    mensagem = "Não encontrado."


class AlteradoPorOutro(ErroDeNegocio):
    codigo = "alterado_por_outro"
    status = HTTPStatus.CONFLICT
    mensagem = "O registro mudou enquanto você editava. Recarregue e tente de novo."


def problema(status: int, codigo: str, titulo: str, **extra: object) -> JSONResponse:
    """Resposta de erro no formato da RFC 9457."""
    corpo = {"status": status, "title": titulo, "codigo": codigo, **extra}
    return JSONResponse(corpo, status, media_type="application/problem+json")


def registrar_erros(app: FastAPI) -> None:
    @app.exception_handler(ErroDeNegocio)
    def negocio(_: Request, erro: ErroDeNegocio) -> JSONResponse:
        return problema(erro.status, erro.codigo, erro.mensagem)

    @app.exception_handler(RequestValidationError)
    def entrada(_: Request, erro: RequestValidationError) -> JSONResponse:
        campos = [{"campo": ".".join(str(p) for p in e["loc"][1:]), "erro": e["msg"]} for e in erro.errors()]
        return problema(HTTPStatus.BAD_REQUEST, "entrada_invalida", "Dados inválidos.", campos=campos)

    @app.exception_handler(HTTPException)
    def http(_: Request, erro: HTTPException) -> JSONResponse:
        resposta = problema(erro.status_code, "http", str(erro.detail))
        resposta.headers.update(erro.headers or {})
        return resposta
