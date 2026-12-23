"""Regra de negócio. Não conhece HTTP nem banco."""

from dataclasses import dataclass, replace
from datetime import datetime
from decimal import Decimal
from enum import StrEnum
from http import HTTPStatus
from uuid import UUID, uuid7

from ..erros import ErroDeNegocio


class PedidoSemItens(ErroDeNegocio):
    codigo = "pedido.sem_itens"
    mensagem = "O pedido precisa de pelo menos um item."


class ItemInvalido(ErroDeNegocio):
    codigo = "pedido.item_invalido"
    mensagem = "Quantidade precisa ser positiva e preço não pode ser negativo."


class NaoPodeCancelar(ErroDeNegocio):
    codigo = "pedido.nao_pode_cancelar"
    status = HTTPStatus.CONFLICT
    mensagem = "Só é possível cancelar um pedido aberto."


class Situacao(StrEnum):
    ABERTO = "aberto"
    ENVIADO = "enviado"
    CANCELADO = "cancelado"


@dataclass(frozen=True, slots=True)
class Item:
    produto: str
    quantidade: int
    preco_unitario: Decimal


@dataclass(frozen=True, slots=True)
class Pedido:
    id: UUID
    cliente_id: str
    criado_em: datetime
    itens: tuple[Item, ...]
    situacao: Situacao = Situacao.ABERTO
    versao: int = 1

    @staticmethod
    def criar(cliente_id: str, itens: tuple[Item, ...], agora: datetime) -> Pedido:
        if not itens:
            raise PedidoSemItens
        if any(i.quantidade <= 0 or i.preco_unitario < 0 for i in itens):
            raise ItemInvalido
        return Pedido(uuid7(), cliente_id, agora, itens)

    @property
    def total(self) -> Decimal:
        return sum((i.quantidade * i.preco_unitario for i in self.itens), Decimal(0))

    def cancelar(self) -> Pedido:
        if self.situacao is not Situacao.ABERTO:
            raise NaoPodeCancelar
        return replace(self, situacao=Situacao.CANCELADO)
