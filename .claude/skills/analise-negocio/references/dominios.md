# Perguntas por tipo de sistema

Ache a linha do sistema e confira o que o pedido deixou de fora. Não transforme a lista em questionário: responda pelo repositório e leve ao dono o que muda o resultado.

| Tipo | Costuma faltar |
| --- | --- |
| Venda | Estoque que acaba durante a compra; preço que muda com o carrinho aberto; devolução parcial; desconto somado; frete; nota fiscal |
| Agenda | Dois no mesmo horário; fuso; remarcar e cancelar até quando; falta; feriado; duração diferente por serviço |
| Financeiro | Arredondamento; estorno; fechamento de mês que não muda mais; quem aprova; conciliação; imposto |
| Assinatura | Troca de plano no meio do mês; cartão recusado; carência; cancelar agora ou no fim; reativar |
| Cadastro de pessoas | Duplicado; quem pode ver; corrigir documento; excluir a pedido (LGPD); homônimo |
| Atendimento, chamado | Prazo e o que o pausa; reabertura; troca de responsável; prioridade |
| Escola, curso | Turma cheia; nota corrigida depois de publicada; aluno que muda de turma; responsável de menor |
| Saúde | Dado sensível; quem viu o prontuário; registro que não se apaga, só se corrige |
| Estoque, logística | Contagem diferente do sistema; perda; lote e validade; transferência em trânsito; unidade de medida |
| Conteúdo | Rascunho, revisão, agendamento, versão anterior, direito de imagem |
| Integração | Quem é a fonte da verdade; o outro sistema fora do ar; dado repetido; carga inicial |

## Requisitos que ninguém pede e todos cobram

Quantas pessoas e registros. Tempo aceitável. Horário em que não pode parar. Quanto dado pode ser perdido. Quem audita. Idiomas e moedas. Acessibilidade. Por quanto tempo guardar.

## Técnicas

| Situação | Use |
| --- | --- |
| Processo com várias pessoas | Fluxo em Mermaid: quem faz, o que decide, para onde vai |
| Registro com ciclo de vida | Tabela de situações: de, para, quem pode, o que dispara |
| Regra com várias condições | Tabela de decisão, uma linha por combinação |
| Pedido grande | Mapa: etapas do usuário em colunas, versão mínima na primeira linha |
| Pessoas usam palavras diferentes | Glossário |

Exemplo de tabela de decisão:

| Cliente novo | Compra acima de R$ 200 | Cupom | Desconto |
| --- | --- | --- | --- |
| sim | sim | não | 10% |
| sim | sim | sim | o maior dos dois, sem somar |
| não | sim | não | 0% |

Combinação que ninguém sabe responder é pergunta para o dono.
