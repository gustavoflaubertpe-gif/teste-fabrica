# Guia de QA

## De onde vêm os casos

| Olhe para | Teste |
| --- | --- |
| Limite | Um abaixo, no limite, um acima |
| Vazio | Nulo, texto vazio, só espaços, lista sem item |
| Texto | Acento, emoji, muito longo, aspas |
| Número | Zero, negativo, decimal, arredondamento, máximo |
| Data | Virada de dia, mês, fuso, ano bissexto |
| Estado | Cada transição proibida |
| Repetição | A mesma operação duas vezes, e ao mesmo tempo |
| Permissão | Sem login, outro usuário, papel menor |
| Falha no meio | Banco ou serviço cai entre um passo e outro |

## Teste ruim e bom

Ruim, porque passa mesmo se o cálculo estiver errado:

```python
pedido = criar_pedido("ana", itens)
assert pedido is not None
```

Bom, porque fixa o resultado que o negócio espera:

```python
pedido = criar_pedido("ana", [Item(quantidade=3, preco=Decimal("2.50"))])
assert pedido.total == Decimal("7.50")
```

Outros sinais de teste ruim: repete a fórmula do código em vez do valor esperado; simula justamente o que deveria testar; depende da ordem; espera com pausa fixa.

## Provar que o teste pega

Escolha as duas ou três regras mais importantes. Em cada uma, inverta a condição ou mude a conta, rode e veja falhar. Desfaça e confirme com `git diff` que nada ficou. Registre quantas mudanças os testes pegaram.

## Defeito bem relatado

Ruim: "O cancelamento não funciona direito."

Bom:

> **Pedido enviado pode ser cancelado (CA-3), grave.**
> Passos: criar pedido, marcar como enviado, `POST /pedidos/{id}/cancelamento`.
> Esperado: 409, situação continua Enviado. Obtido: 204, situação vira Cancelado.
> Teste que mostra: `test_cancelar_pedido_enviado_responde_409`.

## Teste que às vezes falha

É defeito, no teste ou no código. Ache a causa: tempo, ordem, dado compartilhado, concorrência. Rodar de novo até passar não resolve.

## Conferência

- [ ] Li a spec antes do código.
- [ ] Todo critério tem teste que falha se a regra for quebrada.
- [ ] Rodei a suíte inteira e copiei o resultado.
- [ ] Só mexi em arquivos de teste.
