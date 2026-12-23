from alembic import context

from testefabrica.banco import criar_motor, metadados
from testefabrica.config import Config
from testefabrica.pedidos import tabelas  # noqa: F401  registra as tabelas nos metadados

if context.is_offline_mode():
    raise SystemExit("Rode com acesso ao banco.")

# Os testes passam a conexão pronta; na linha de comando, vem da configuração.
url = context.config.attributes.get("banco_url") or Config().banco_url
with criar_motor(url).connect() as conexao:
    context.configure(connection=conexao, target_metadata=metadados)
    with context.begin_transaction():
        context.run_migrations()
