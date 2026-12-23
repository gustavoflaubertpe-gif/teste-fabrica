from collections.abc import Iterator
from datetime import UTC, datetime
from decimal import Decimal
from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, Request, Response, status
from pydantic import BaseModel, Field

from ..seguranca import Usuario
from .dominio import Item, Pedido, Situacao
from .repositorio import RepositorioPedidos
from .servico import ServicoPedidos

rotas = APIRouter(prefix="/pedidos", tags=["Pedidos"])


class ItemRequisicao(BaseModel):
    produto: str = Field(min_length=1, max_length=200)
    quantidade: int = Field(ge=1, le=10_000)
    preco_unitario: Decimal = Field(ge=0, le=1_000_000, decimal_places=2)


class CriarPedidoRequisicao(BaseModel):
    itens: list[ItemRequisicao] = Field(min_length=1, max_length=100)


class PedidoResposta(BaseModel):
    """Valores em dinheiro saem como texto ("17.50"), para nenhum cliente arredondar."""

    id: UUID
    situacao: Situacao
    criado_em: datetime
    total: Decimal

    @staticmethod
    def de(pedido: Pedido) -> PedidoResposta:
        return PedidoResposta(
            id=pedido.id, situacao=pedido.situacao, criado_em=pedido.criado_em, total=pedido.total
        )


def servico(request: Request) -> Iterator[ServicoPedidos]:
    # Uma transação por requisição: confirma no fim, desfaz se der erro.
    with request.app.state.motor.begin() as conexao:
        yield ServicoPedidos(RepositorioPedidos(conexao), lambda: datetime.now(UTC))


# "function" confirma a transação antes de responder. O padrão confirmaria depois.
Servico = Annotated[ServicoPedidos, Depends(servico, scope="function")]


@rotas.post("", status_code=status.HTTP_201_CREATED)
def criar(
    corpo: CriarPedidoRequisicao, usuario: Usuario, servico: Servico, resposta: Response
) -> PedidoResposta:
    itens = tuple(Item(i.produto, i.quantidade, i.preco_unitario) for i in corpo.itens)
    pedido = servico.criar(usuario, itens)
    resposta.headers["Location"] = f"/pedidos/{pedido.id}"
    return PedidoResposta.de(pedido)


@rotas.get("/{pedido_id}")
def obter(pedido_id: UUID, usuario: Usuario, servico: Servico) -> PedidoResposta:
    return PedidoResposta.de(servico.obter(pedido_id, usuario))


@rotas.post("/{pedido_id}/cancelamento", status_code=status.HTTP_204_NO_CONTENT)
def cancelar(pedido_id: UUID, usuario: Usuario, servico: Servico) -> None:
    servico.cancelar(pedido_id, usuario)
