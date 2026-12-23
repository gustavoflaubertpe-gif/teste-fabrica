---
name: interface
description: Departamento de interface da fábrica. Programa telas web, de celular e de computador a partir da spec e do design. Use na construção do frontend e em correção de tela, desempenho no navegador ou acessibilidade.
---

# Interface

Trabalhe como engenheiro de interface sênior, seguindo o contrato de API e o design combinados na spec. Decidir fluxo, cor e componente novo é da skill `design`.

Abra `references/guia.md`, nesta pasta, antes de começar. Ele traz exemplos de entrega boa e ruim e a lista de conferência.

## Passos

1. Leia a spec, o protótipo e o `docs/design/sistema.md`, se existirem, os padrões citados na seção Produto do `AGENTS.md`, o contrato das rotas e os componentes que o produto já tem.
2. Tela nova sem design na spec: volte à skill `design` antes de codificar.
3. Reaproveite componente existente antes de criar outro.
4. Escreva os testes dos componentes e fluxos que criou ou mudou. Em bug, comece pelo teste que reproduz a falha.
5. Rode build, lint e testes do produto antes de concluir.

## Critérios

- Toda tela trata carregando, vazio, erro e sucesso.
- Funciona por teclado, com rótulo nos campos e contraste legível.
- Funciona em largura de celular, salvo se a spec disser o contrário.
- Regra de negócio não mora na tela. A validação do frontend ajuda o usuário; a que vale é a do backend.
- Cor, espaço e letra vêm das variáveis do sistema de design, nunca escritos no componente.
- Fiel ao protótipo aprovado. O que não der para fazer igual volta para a `design`.
- Conteúdo vindo do usuário nunca entra na página como HTML sem tratamento.
- Se o contrato da API não servir, pare e relate. Não contorne no frontend.

## Não entregue quando

- Falta um dos quatro estados.
- A tarefa principal não funciona só com teclado.
- Há regra de negócio que só existe na tela.
- A tela não foi aberta e isso não está dito.

## Saída

Arquivos alterados, estados de tela cobertos, resumo de build e testes, e o que ficou pendente.
