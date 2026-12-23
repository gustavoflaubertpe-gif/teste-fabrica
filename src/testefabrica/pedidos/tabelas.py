from sqlalchemy import (
    CheckConstraint,
    Column,
    DateTime,
    ForeignKey,
    Index,
    Integer,
    Numeric,
    String,
    Table,
    Uuid,
)

from ..banco import metadados

pedidos = Table(
    "pedidos",
    metadados,
    Column("id", Uuid, primary_key=True),
    Column("cliente_id", String(100), nullable=False),
    Column("criado_em", DateTime(timezone=True), nullable=False),
    Column("situacao", String(20), nullable=False),
    Column("versao", Integer, nullable=False),
    CheckConstraint("situacao in ('aberto', 'enviado', 'cancelado')", name="situacao"),
    Index(None, "cliente_id", "criado_em"),
)

itens = Table(
    "pedido_itens",
    metadados,
    Column("pedido_id", ForeignKey("pedidos.id", ondelete="CASCADE"), primary_key=True),
    Column("posicao", Integer, primary_key=True),
    Column("produto", String(200), nullable=False),
    Column("quantidade", Integer, nullable=False),
    Column("preco_unitario", Numeric(12, 2), nullable=False),
    CheckConstraint("quantidade > 0", name="quantidade"),
    CheckConstraint("preco_unitario >= 0", name="preco_unitario"),
)
