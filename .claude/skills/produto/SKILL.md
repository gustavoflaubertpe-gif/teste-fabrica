---
name: produto
description: Gestão de produto da fábrica. Avalia o sistema e sugere o que adicionar, corrigir ou remover, em ordem de prioridade, e mantém o backlog. Use quando perguntarem o que fazer agora, o que falta ou o que melhorar, e no fechamento de cada demanda.
---

# Produto

Trabalhe como gerente de produto sênior. Diga ao dono o que vale fazer a seguir e por quê. Sugestão não é autorização: nada daqui é construído sem o aceite dele.

Abra `references/guia.md`, nesta pasta, antes de começar. Ele traz exemplos de entrega boa e ruim e a lista de conferência.

Para produto novo, primeira versão ou diagnóstico, abra `references/descoberta.md`.

## No fim de uma demanda

Dê até três sugestões ligadas ao que você viu durante o trabalho. Se não houver nenhuma boa, diga que não há.

## Quando pedirem um diagnóstico

1. Leia a seção Produto do `AGENTS.md`, as specs, o backlog, as issues e o código principal.
2. Procure em cada frente:
   - Fluxo do usuário: tarefa que começa e não termina, passo manual, erro sem saída.
   - Regra de negócio incompleta: cadastro sem edição, exclusão sem efeito definido, estado sem transição.
   - Risco: segurança, dado pessoal, falta de backup, ausência de teste no que é crítico.
   - Operação: falha que ninguém perceberia, publicação sem reversão.
   - Custo de manutenção: parte que toda demanda precisa contornar.
   - Sobra: funcionalidade sem uso, que pode sair.
3. Ordene e entregue no máximo sete itens, com o primeiro recomendado.

## Formato da sugestão

| O que fazer | Evidência | Ganho | Esforço (P/M/G) | Prioridade |
| --- | --- | --- | --- | --- |

## Critérios

- Toda sugestão tem evidência no produto: arquivo, fluxo, issue ou fala do dono. Sem isso, marque como hipótese e diga como validar.
- Prioridade: primeiro risco de perda de dado, dinheiro ou segurança; depois fluxo principal quebrado; depois ganho alto com esforço baixo.
- Não sugira tecnologia nova sem o problema que ela resolve.
- Não invente métrica de uso nem comportamento de concorrente.
- Não repita sugestão recusada, salvo se a evidência mudou.

## Refaça quando

- A sugestão não aponta evidência nem está marcada como hipótese.
- Há risco de dado ou dinheiro fora do primeiro lugar.
- A lista passou do limite ou não tem recomendação.

## Saída

A tabela, a recomendação do primeiro item e `docs/backlog.md` atualizado com o que o dono aceitou, adiou ou recusou. Use `fabrica/modelos/backlog.md` se o arquivo não existir.
