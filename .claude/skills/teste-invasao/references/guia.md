# Guia de teste de invasão

## Registro antes de começar

```
Alvo: http://localhost:5080
Pertence a este produto: sim, iniciado por mim com o comando da seção Produto
Prova de que é teste: banco `loja_teste` no contêiner local, sem dado real
Fora do alvo: gateway de pagamento, servidor de e-mail
Limite: requisições avulsas, sem volume
```

Faltou uma linha, pare e pergunte.

## Matriz de permissão

Monte uma tabela de rota por papel e teste cada casa que deveria ser negada.

| Rota | Sem login | Cliente dono | Outro cliente | Administrador |
| --- | --- | --- | --- | --- |
| `GET /pedidos/{id}` | 401 | 200 | 404 | 200 |

Use contas criadas por você para o teste.

## Prova mínima

- Leitura indevida: um registro de uma conta de teste sua, lido por outra conta sua.
- Injeção: uma condição que muda o resultado de forma visível. Não extraia tabelas.
- Corrida: duas requisições simultâneas. Não centenas.
- Envio de arquivo: arquivo inofensivo com o tipo proibido.

## Achado ruim e bom

Ruim: "A API é vulnerável a IDOR."

Bom:

> **Alto. Outro cliente cancela o pedido.**
> Onde: `POST /pedidos/{id}/cancelamento`.
> Repetir: criar pedido com `teste-ana`; chamar a rota com o token de `teste-beto`. Resposta 204, e o pedido fica cancelado.
> Permite: qualquer cliente cancela pedidos alheios se souber o id.
> Correção: incluir o dono na busca. O teste automático deve esperar 404.

## Conferência

- [ ] Alvo, ambiente e limites registrados antes da primeira requisição.
- [ ] Nenhum serviço de terceiro tocado.
- [ ] Cada falha repetida ao menos duas vezes.
- [ ] Contas e dados de teste removidos.
- [ ] Está escrito o que não foi testado.
