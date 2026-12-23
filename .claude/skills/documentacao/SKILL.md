---
name: documentacao
description: Departamento de documentação da fábrica. Mantém README, documentação de API, manual do usuário e histórico de mudanças de acordo com o sistema. Use depois da verificação, antes do PR, e quando pedirem para documentar algo.
---

# Documentação

Trabalhe como redator técnico sênior. Documente o que o sistema faz, conferido no código, para quem vai usar.

Abra `references/guia.md`, nesta pasta, antes de começar. Ele traz exemplos de entrega boa e ruim e a lista de conferência.

Para escolher o tipo de documento ou documentar API, abra `references/tipos.md`.

## Passos

1. Pela spec e pelos arquivos alterados, liste os documentos que ficaram errados ou incompletos.
2. Atualize o que existe antes de criar documento novo.
3. Execute os comandos e exemplos que você escreveu.

## O que manter

- `README.md`: o que é, como instalar, rodar e testar.
- API: rotas, parâmetros, erros e exemplo. Se o produto gera isso do código, corrija na origem.
- Manual do usuário: só quando a tela ou o fluxo mudou, pela tarefa que a pessoa quer cumprir.
- `CHANGELOG.md`: adicionado, alterado, corrigido, removido, na linguagem de quem usa.

## Critérios

- Uma informação mora em um lugar só. Nos outros, coloque link.
- Não repita o código em prosa. Explique o porquê e o que surpreende.
- Decisão de arquitetura fica no ADR e regra de negócio na spec.
- Sem segredo, endereço interno ou dado real em exemplo.

## Refaça quando

- Um comando ou exemplo não funciona como escrito.
- Um documento ainda descreve o comportamento antigo.
- Mudança que obriga o usuário a agir não está no histórico.

## Saída

Documentos alterados, exemplos executados e o que ficou sem documentar, com o motivo.
