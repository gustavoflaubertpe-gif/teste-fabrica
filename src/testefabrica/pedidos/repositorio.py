from uuid import UUID

from sqlalchemy import Connection, insert, select, update

from ..erros import AlteradoPorOutro
from .dominio import Item, Pedido, Situacao
from .tabelas import itens, pedidos


class RepositorioPedidos:
    def __init__(self, conexao: Connection) -> None:
        self._conexao = conexao

    def adicionar(self, pedido: Pedido) -> None:
        self._conexao.execute(
            insert(pedidos).values(
                id=pedido.id,
                cliente_id=pedido.cliente_id,
                criado_em=pedido.criado_em,
                situacao=pedido.situacao,
                versao=pedido.versao,
            )
        )
        self._conexao.execute(
            insert(itens),
            [
                {
                    "pedido_id": pedido.id,
                    "posicao": posicao,
                    "produto": item.produto,
                    "quantidade": item.quantidade,
                    "preco_unitario": item.preco_unitario,
                }
                for posicao, item in enumerate(pedido.itens)
            ],
        )

    def obter_do_cliente(self, pedido_id: UUID, cliente_id: str) -> Pedido | None:
        # O dono entra na busca: pedido de outra pessoa é igual a pedido que não existe.
        filtro = (pedidos.c.id == pedido_id) & (pedidos.c.cliente_id == cliente_id)
        linha = self._conexao.execute(select(pedidos).where(filtro)).one_or_none()
        if linha is None:
            return None
        busca_itens = select(itens).where(itens.c.pedido_id == pedido_id).order_by(itens.c.posicao)
        return Pedido(
            id=linha.id,
            cliente_id=linha.cliente_id,
            criado_em=linha.criado_em,
            situacao=Situacao(linha.situacao),
            versao=linha.versao,
            itens=tuple(
                Item(i.produto, i.quantidade, i.preco_unitario) for i in self._conexao.execute(busca_itens)
            ),
        )

    def atualizar_situacao(self, pedido: Pedido) -> None:
        # A versão impede que duas alterações simultâneas se sobrescrevam.
        alterado = self._conexao.execute(
            update(pedidos)
            .where(pedidos.c.id == pedido.id, pedidos.c.versao == pedido.versao)
            .values(situacao=pedido.situacao, versao=pedido.versao + 1)
        )
        if alterado.rowcount == 0:
            raise AlteradoPorOutro
