import logging
from collections.abc import Callable
from datetime import datetime
from uuid import UUID

from ..erros import NaoEncontrado
from .dominio import Item, Pedido
from .repositorio import RepositorioPedidos

log = logging.getLogger(__name__)


class ServicoPedidos:
    def __init__(self, pedidos: RepositorioPedidos, agora: Callable[[], datetime]) -> None:
        self._pedidos = pedidos
        self._agora = agora

    def criar(self, cliente_id: str, itens: tuple[Item, ...]) -> Pedido:
        pedido = Pedido.criar(cliente_id, itens, self._agora())
        self._pedidos.adicionar(pedido)
        log.info("pedido criado id=%s", pedido.id)
        return pedido

    def obter(self, pedido_id: UUID, cliente_id: str) -> Pedido:
        pedido = self._pedidos.obter_do_cliente(pedido_id, cliente_id)
        if pedido is None:
            raise NaoEncontrado
        return pedido

    def cancelar(self, pedido_id: UUID, cliente_id: str) -> None:
        self._pedidos.atualizar_situacao(self.obter(pedido_id, cliente_id).cancelar())
        log.info("pedido cancelado id=%s", pedido_id)
