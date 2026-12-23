"""inicial

Revision ID: 0001
Revises:
"""

import sqlalchemy as sa
from alembic import op

revision = "0001"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "pedidos",
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column("cliente_id", sa.String(length=100), nullable=False),
        sa.Column("criado_em", sa.DateTime(timezone=True), nullable=False),
        sa.Column("situacao", sa.String(length=20), nullable=False),
        sa.Column("versao", sa.Integer(), nullable=False),
        sa.CheckConstraint(
            "situacao in ('aberto', 'enviado', 'cancelado')", name=op.f("ck_pedidos_situacao")
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_pedidos")),
    )
    op.create_index(op.f("ix_pedidos_cliente_id"), "pedidos", ["cliente_id", "criado_em"], unique=False)
    op.create_table(
        "pedido_itens",
        sa.Column("pedido_id", sa.Uuid(), nullable=False),
        sa.Column("posicao", sa.Integer(), nullable=False),
        sa.Column("produto", sa.String(length=200), nullable=False),
        sa.Column("quantidade", sa.Integer(), nullable=False),
        sa.Column("preco_unitario", sa.Numeric(precision=12, scale=2), nullable=False),
        sa.CheckConstraint("preco_unitario >= 0", name=op.f("ck_pedido_itens_preco_unitario")),
        sa.CheckConstraint("quantidade > 0", name=op.f("ck_pedido_itens_quantidade")),
        sa.ForeignKeyConstraint(
            ["pedido_id"], ["pedidos.id"], name=op.f("fk_pedido_itens_pedido_id"), ondelete="CASCADE"
        ),
        sa.PrimaryKeyConstraint("pedido_id", "posicao", name=op.f("pk_pedido_itens")),
    )


def downgrade() -> None:
    op.drop_table("pedido_itens")
    op.drop_index(op.f("ix_pedidos_cliente_id"), table_name="pedidos")
    op.drop_table("pedidos")
