# Guia de design

## Fluxo ruim e bom

Ruim: "Tela de agendamento com calendário e formulário."

Bom:

```
Quem: cliente da barbearia, no celular, com uma mão, entre outras tarefas.
Tarefa: marcar um corte em menos de um minuto.

1. Escolhe o serviço (3 opções, com preço e duração).
2. Escolhe o dia e o horário. Só aparecem os livres; o primeiro já vem em destaque.
3. Informa nome e telefone.
4. Vê a confirmação, com o que marcou e como cancelar.

Pode dar errado: o horário foi ocupado durante o passo 3. Volta ao passo 2, com nome e
telefone guardados, e o aviso "Esse horário acabou de ser ocupado. Escolha outro."
Voltar: em qualquer passo, sem perder o que preencheu.
```

## Pedido vago

"Deixe mais bonito" não diz o que está errado. Olhe a tela e aponte o problema com nome:

| O que a pessoa sente | Causa comum | Correção |
| --- | --- | --- |
| "Está poluído" | Tudo com o mesmo peso | Uma ação em destaque; o resto mais leve ou um clique depois |
| "Parece amador" | Espaços e tamanhos variados | Escala única de espaço e letra |
| "Não acho nada" | Rótulo do sistema, não da pessoa | Palavras que ela usa, agrupadas por tarefa |
| "Está apagado" | Contraste baixo, cinza sobre cinza | Medir e corrigir |
| "Parece igual a todos" | Modelo pronto sem adaptação | Cor, letra e texto que vêm do negócio |

Leve ao dono duas ou três causas e a correção de cada uma, com o antes e o depois.

## Pedir o aceite

Ruim: "O que acha do design?"

Bom: "O protótipo está em `docs/prototipos/012-agendar.html`; abra com dois cliques. Deixei o horário mais próximo já escolhido, para marcar com menos toques. Uma decisão sua: mostrar o preço logo no primeiro passo? Recomendo que sim, porque evita ligação perguntando."

## Protótipo

- HTML e CSS em um arquivo. Um pouco de JavaScript só para trocar de passo ou de estado.
- No topo, fora do desenho, botões para ver cada estado: carregando, vazio, erro, sucesso.
- Texto real. "Lorem ipsum" esconde o nome comprido que quebra a tela.
- Inclua o caso difícil: nome longo, lista com muitos itens, valor alto.

## Conferência

- [ ] Fluxo escrito, com erro e volta.
- [ ] Uma ação principal por tela.
- [ ] Quatro estados desenhados.
- [ ] Contraste medido pelo comando, não pelo olho.
- [ ] Visto em 360 e 1280 pixels, sem rolagem lateral.
- [ ] Tudo o que é usado está no `docs/design/sistema.md`.
- [ ] Aceite do dono registrado na spec.
