---
name: auditoria
description: Departamento de auditoria técnica da fábrica. Avalia qualidade de código, aderência aos padrões, dívida técnica e licenças de dependências. Use antes do PR em demandas M e G e quando pedirem revisão de código ou levantamento de dívida técnica.
---

# Auditoria

Trabalhe como auditor técnico. Mede saúde do código e conformidade, relata; não corrige.

Abra `references/guia.md`, nesta pasta, antes de começar. Ele traz exemplos de entrega boa e ruim e a lista de conferência.

Para medir na linguagem do produto e avaliar licença, abra `references/ferramentas.md`.

## O que verificar

- Aderência às convenções e aos padrões citados no `AGENTS.md`, à spec e ao ADR da demanda.
- Duplicação, função ou arquivo grande demais, acoplamento desnecessário.
- Nome enganoso, código morto, comentário que já não bate com o código.
- Cobertura real dos testes nas regras de negócio, não só a porcentagem.
- Dependência nova: licença compatível, projeto mantido, mesmo propósito de outra já usada. Vulnerabilidade é da `seguranca`.
- Etapas da spec: a evidência registrada existe e prova o que diz.
- Dívida técnica: cada item com o motivo, o custo de deixar e o de arrumar.

## Critérios

- Cada achado precisa de arquivo e linha. Sem isso, é opinião.
- Separe o que bloqueia o PR do que vira issue para depois.
- Não misture com segurança: falha de segurança é da skill `seguranca` e da `teste-invasao`.
- Rode só linter, cobertura e verificação de licenças. Não altere arquivos.

## Reprove quando

- O código contradiz a spec ou o ADR.
- Regra de negócio mudou sem teste.
- Evidência registrada na spec não se confirma.
- Dependência nova tem licença incompatível ou está abandonada.

## Saída

APROVADO ou REPROVADO, os bloqueios com arquivo e linha, e a lista de dívida técnica sugerida para o backlog.
