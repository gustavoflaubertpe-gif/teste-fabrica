# Guia de análise de negócio

## Perguntas que revelam regra escondida

- Quem pode fazer isso, e quem não pode nem ver?
- O que acontece com o que já está cadastrado?
- Dá para desfazer? Até quando?
- E se fizer duas vezes? E se duas pessoas fizerem ao mesmo tempo?
- Qual o mínimo, o máximo, o vazio?
- Quem precisa ser avisado?
- O que conta como certo no fim do mês, no relatório ou no fiscal?

Responda pelo repositório primeiro. Leve ao dono só o que sobrar e mudar o resultado.

## Do pedido ao critério

Pedido: "quero cupom de desconto".

Ruim:

- CA-1: O sistema deve ter cupons de desconto.
- CA-2: O desconto deve funcionar corretamente.

Bom:

- RN-1: cupom tem código, percentual de 1 a 100 e validade (fonte: dono).
- RN-2: um cupom por pedido (fonte: suposição, a confirmar).
- CA-1: Dado um pedido aberto de R$ 100,00 e o cupom DEZ de 10%, quando o cliente aplica o cupom, então o total passa a R$ 90,00.
- CA-2: Dado um cupom vencido ontem, quando o cliente aplica, então o total não muda e aparece "Cupom vencido".
- CA-3: Dado um pedido que já tem cupom, quando aplica outro, então o segundo é recusado e o primeiro continua.
- CA-4: Dado um pedido enviado, quando aplica o cupom, então é recusado.

## Pergunta ao dono

Ruim: "Como você quer que funcione o arredondamento?"

Bom: "10% de R$ 0,99 dá R$ 0,099. Recomendo arredondar o desconto para baixo, em centavos, para nunca dar mais do que o anunciado. Pode ser?"

## Conferência

- [ ] Alguém de fora entende o problema só lendo a seção.
- [ ] Cada regra tem fonte ou está marcada como suposição.
- [ ] Há critério para o caminho feliz, para cada recusa e para quem não tem permissão.
- [ ] Cada critério tem dado de exemplo e resultado que se vê.
- [ ] Está escrito o que fica de fora.
- [ ] Nenhum critério fala de tabela, classe ou tecnologia.
