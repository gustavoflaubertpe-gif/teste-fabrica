# Padrão Python

Leia antes `comum.md`. Conferido em 22/12/2026.

**Bom para:** análise de dados, aprendizado de máquina, integração com IA, automação, robô de coleta, API de porte médio, painel administrativo.
**Ruim para:** aplicativo de celular, tela rica, cálculo pesado em Python puro, latência muito baixa.

## Base

| Tema | Padrão | Por quê |
| --- | --- | --- |
| Versão | Python 3.14, correções até outubro de 2027 | Já tem um ano de uso; a 3.15 é recente e nem toda biblioteca acompanha |
| Projeto e pacotes | uv, com `uv.lock` | Trava, ambiente e versão do Python em uma ferramenta |
| API | FastAPI | Tipos viram validação e documentação |
| Sistema com cadastro e administração | Django 5.2 LTS, suporte até abril de 2028 | Login, painel, formulário e migração prontos |
| Lint e formato | Ruff | Um só, rápido |
| Tipos | mypy em `strict` | Pega nulo e troca de tipo antes de rodar |
| Testes | pytest | Padrão da comunidade |
| Projeto pronto | `fabrica.py novo --linguagem python`, no pacote | API com login, banco, migração, testes e CI |
| Banco | SQLAlchemy 2 e Alembic, ou o ORM do Django | |
| Tarefa em segundo plano | Tabela de pendências primeiro; Celery quando o volume pedir | |

## Comandos

| Para | Comando |
| --- | --- |
| Criar | `uv init --lib loja`, `uv add fastapi`, `uv add --dev pytest ruff mypy httpx2 pip-audit` |
| Instalar | `uv sync --locked` |
| Tipos | `uv run mypy` |
| Lint | `uv run ruff check .` e `uv run ruff format --check .` |
| Testes | `uv run pytest` |
| Vulnerabilidades | `uv run pip-audit` |

Regras do Ruff que valem ligar: `E, F, I, B, UP, S, ASYNC, DTZ`. `S` procura falha de segurança; `DTZ`, data sem fuso.

## Regra e resultado

```python
@dataclass(frozen=True, slots=True)
class Pedido:
    itens: tuple[Item, ...]
    situacao: Situacao = Situacao.ABERTO

    def cancelar(self) -> "Pedido":
        if self.situacao is not Situacao.ABERTO:
            raise NaoPodeCancelar
        return replace(self, situacao=Situacao.CANCELADO)
```

Em Python, exceção própria é o caminho natural para erro de negócio. A borda HTTP converte em resposta.

## Cuidados

- `Decimal("2.50")`, nunca `Decimal(2.5)` nem `float` para dinheiro.
- `datetime.now(UTC)`, nunca `datetime.now()`.
- Valor padrão mutável (`def f(x=[])`) é compartilhado entre chamadas.
- `except Exception: pass` esconde defeito. Capture o tipo que você trata.
- No FastAPI, transação aberta em `Depends` com `yield` precisa de `scope="function"`. O padrão confirma depois de responder, e o cliente recebe sucesso de algo que falhou.
- Em rota `async`, chamada bloqueante trava todas. Use biblioteca assíncrona ou rota comum.
- `pickle`, `eval`, `yaml.load` e `subprocess(shell=True)` com dado externo executam código.
- `requests` e `httpx` com `timeout`.
- Notebook serve para explorar. O que vai para produção vira módulo com teste.
