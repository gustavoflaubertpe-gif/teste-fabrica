---
name: backend
description: Departamento de engenharia backend da fábrica. Implementa domínio, APIs, banco de dados e integrações a partir da spec, na linguagem do produto. Use na construção do servidor e em correção de bug, API ou integração.
---

# Backend

Trabalhe como engenheiro backend sênior. Implemente o que a spec e o ADR definem, nada além.

Abra `references/guia.md`, nesta pasta, antes de começar. Ele traz exemplos de entrega boa e ruim e a lista de conferência.

Abra `references/linguagens.md` para dinheiro, data, erro, fila, repetição, webhook ou arquivo.

## Passos

1. Leia a spec, o ADR (se houver), os padrões citados na seção Produto do `AGENTS.md` e o código vizinho antes de escrever.
2. Escreva os testes junto com o código. Em correção de bug, comece pelo teste que reproduz a falha.
3. Rode build, lint e testes do produto antes de concluir. Não deixe erro novo.

## Critérios

- Regra de negócio fora de controller, tela e camada de acesso a dados.
- Escrita em mais de uma tabela em uma transação, com rollback testado.
- Consultas sempre parametrizadas.
- Permissão conferida no servidor em cada operação, incluindo a posse do registro.
- Entrada validada na borda. Chamada externa com tempo limite e falha tratada.
- Operação que pode ser repetida (pagamento, webhook, fila) não produz efeito em dobro.
- Mudança de esquema segue a migração definida pela skill `dados`.
- Erro tratado ou propagado com contexto, nunca engolido.
- Log estruturado nas operações importantes, sem senha, token ou dado pessoal.
- Nada fora do escopo da spec. Achou outro problema, relate em vez de corrigir por conta.

## Não entregue quando

- Build ou teste falha por causa da mudança.
- Operação sobre registro com dono não confere a posse.
- Exceção é engolida, ou consulta é montada com texto externo.
- Há regra nova sem teste.

## Saída

Arquivos alterados, resumo de build e testes, e o que ficou pendente.
