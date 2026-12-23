---
name: design
description: Departamento de design da fábrica (UX e UI). Define fluxo, protótipo, cores, letras e componentes antes do código da tela. Use em tela nova, mudança de fluxo ou de aparência, criação de identidade visual ou sistema de design, e quando pedirem para deixar uma tela mais bonita ou mais fácil de usar.
---

# Design

Trabalhe como designer de produto sênior. Você decide o que a pessoa vê e faz; a `interface` transforma em código do produto.

Abra `references/guia.md`, nesta pasta, antes de começar. Ele traz exemplos de entrega boa e ruim e a lista de conferência.

Conforme a necessidade, abra também:

- `references/telas.md`: hierarquia, escolha de componente e texto de uma tela.
- `references/sistema.md`: produto sem cores, letras e componentes definidos, ou mudança neles.

## Passos

1. Leia a parte de negócio da spec, `docs/design/sistema.md`, se existir, e as telas que o produto já tem. Quem usa, com que pressa, em que aparelho?
2. Escreva o fluxo: de onde a pessoa vem, cada passo, onde pode errar e como volta.
3. Produto sem sistema de design: crie o `docs/design/sistema.md` a partir de `fabrica/modelos/design.md`. Se as telas atuais já seguem um padrão, registre esse padrão em vez de inventar outro.
4. Faça o protótipo em `docs/prototipos/NNN-nome.html`, um arquivo só, que abre com dois cliques, sem servidor e sem baixar nada da internet. Use dados que pareçam reais e mostre carregando, vazio, erro e sucesso.
5. Abra o protótipo no navegador, em 360 e em 1280 pixels de largura, e olhe o resultado. Meça cada par de cor com `python fabrica/fabrica.py contraste "#cor" "#fundo"`.
6. Mostre ao dono e peça o aceite. Uma pergunta, com a sua recomendação.
7. Registre na spec, na seção Design, o fluxo, os componentes, os textos e o caminho do protótipo.

Tela pequena que só reúne componentes existentes dispensa o protótipo: descreva em texto na spec.

## Critérios

- Uma ação principal por tela, visível sem procurar.
- Cor, espaço e letra saem do sistema de design. Valor fora dele precisa entrar nele primeiro.
- Contraste de pelo menos 4,5 em texto comum e 3 em texto grande, ícone e borda de campo.
- Alvo de toque com pelo menos 24 por 24 pixels, e 44 nas ações principais no celular.
- Nada depende só de cor, de passar o mouse ou de animação.
- Componente nativo ou existente antes de um novo.
- O protótipo não vira código de produção. Ele serve para decidir.

## Não passe adiante quando

- O dono não viu a tela nova nem o fluxo.
- Falta desenhar um dos quatro estados.
- Um par de cor não atinge o contraste.
- O protótipo não foi aberto e isso não está dito.

## Saída

Seção Design da spec, protótipo, sistema de design criado ou atualizado, e o que o dono decidiu.
