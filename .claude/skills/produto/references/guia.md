# Guia de produto

## Sugestão ruim e boa

Ruim: "Adicionar inteligência artificial para melhorar a experiência."

Bom:

| O que fazer | Evidência | Ganho | Esforço | Prioridade |
| --- | --- | --- | --- | --- |
| Exigir login em `GET /pedidos/{id}` | `rotas.ts:21` não confere o usuário; a resposta traz o nome do cliente | Fecha vazamento de dado pessoal | P | 1 |
| Tela para reenviar e-mail que falhou | `envio_email.py:60` só registra a falha; três issues pedem reenvio | Tira trabalho manual do suporte | M | 2 |

## Como pesar

1. Há perda de dado, dinheiro ou exposição em curso? Vem primeiro, qualquer que seja o esforço.
2. O fluxo principal termina? Se não, vem depois do risco.
3. Entre os demais, compare quantas pessoas ganham, com que frequência e quanto custa.

Diga o que você não sabe. "Não há métrica de uso, então a ordem do item 3 em diante é estimativa."

## Perguntas para achar lacuna

- O que o usuário faz logo antes e logo depois desta tela?
- O que acontece com o registro que ficou errado?
- Se isso parar de madrugada, quem descobre e como?
- O que alguém faz hoje em planilha por fora?
- O que existe e ninguém usa?

## Conferência

- [ ] Cada item tem evidência que se pode abrir, ou está marcado como hipótese.
- [ ] No máximo três itens no fim de demanda, sete no diagnóstico.
- [ ] O primeiro item está recomendado, com o motivo.
- [ ] Nada foi construído sem o aceite do dono.
