from datetime import UTC, datetime
from decimal import Decimal

import pytest

from testefabrica.pedidos.dominio import (
    Item,
    ItemInvalido,
    NaoPodeCancelar,
    Pedido,
    PedidoSemItens,
    Situacao,
)

AGORA = datetime(2026, 1, 2, tzinfo=UTC)
CANETA = Item("Caneta", 3, Decimal("2.50"))


def test_total_soma_quantidade_vezes_preco() -> None:
    pedido = Pedido.criar("ana", (CANETA, Item("Caderno", 1, Decimal("10.00"))), AGORA)

    assert pedido.total == Decimal("17.50")


def test_sem_itens_e_recusado() -> None:
    with pytest.raises(PedidoSemItens):
        Pedido.criar("ana", (), AGORA)


@pytest.mark.parametrize("item", [Item("Caneta", 0, Decimal(1)), Item("Caneta", 1, Decimal(-1))])
def test_item_invalido_e_recusado(item: Item) -> None:
    with pytest.raises(ItemInvalido):
        Pedido.criar("ana", (item,), AGORA)


def test_so_cancela_pedido_aberto() -> None:
    cancelado = Pedido.criar("ana", (CANETA,), AGORA).cancelar()

    assert cancelado.situacao is Situacao.CANCELADO
    with pytest.raises(NaoPodeCancelar):
        cancelado.cancelar()
