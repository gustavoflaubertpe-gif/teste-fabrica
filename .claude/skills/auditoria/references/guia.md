# Guia de auditoria

## Bloqueia ou vira dívida

| Achado | Destino |
| --- | --- |
| Código contradiz a spec ou o ADR | Bloqueia |
| Regra de negócio alterada sem teste | Bloqueia |
| Evidência da spec que não se confirma | Bloqueia |
| Exceção engolida em operação que grava | Bloqueia |
| Dependência sem licença compatível | Bloqueia |
| Mesma regra escrita em dois lugares por esta mudança | Bloqueia |
| Duplicação que já existia | Dívida |
| Função longa, mas clara e testada | Dívida ou nada |
| Preferência de estilo | Nada. Se importa, vira regra do lint |

## Achado ruim e bom

Ruim: "O código está acoplado e precisa ser refatorado."

Bom:

> **Bloqueio.** `servico_pedidos.py:88` repete a regra de cancelamento de `pedido.py:52`, sem a checagem de pedido enviado. As duas já divergem: por este caminho, pedido enviado é cancelado. Correção: chamar `pedido.cancelar()`.

## Dívida

| Item | Onde | Custo de deixar | Custo de arrumar |
| --- | --- | --- | --- |
| Cálculo de frete em três lugares | `frete.ts:20`, `checkout.ts:71`, `relatorio.ts:15` | Toda mudança de tabela exige três correções, e a última esqueceu uma | M |

## O que olhar no código feito por IA

- Método ou pacote que não existe, ou parâmetro inventado.
- Camada, interface ou opção que ninguém pediu.
- Tratamento para caso impossível escondendo o caso possível.
- Comentário que repete a linha de baixo.
- Teste que só confere a simulação.
- Arquivo solto ou código morto de uma tentativa anterior.

## Conferência

- [ ] Li a spec, depois a mudança inteira, depois quem chama.
- [ ] Todo achado tem arquivo, linha e consequência.
- [ ] Bloqueio separado de dívida.
- [ ] Conferi ao menos uma evidência da tabela de etapas por amostra.
