# Guia da esteira

## Classificar sem errar

| Pedido | Classe | Motivo |
| --- | --- | --- |
| "O botão está desalinhado no celular" | P | Local, sem contrato nem dado |
| "O total do pedido sai errado" | M | Correção pequena, mas mexe com dinheiro |
| "Quero exportar a lista em CSV" | M | Funcionalidade nova na arquitetura atual |
| "Quero exportar a lista de clientes em CSV" | M | Tem dado pessoal: a etapa `seguranca` é obrigatória |
| "Coloque login com Google" | G | Autenticação |
| "Troque o campo endereço por três campos" | G | Muda modelo e migra dado |
| "Atualize as dependências" | M | Se houver versão maior com quebra, G |

O tamanho do código não define a classe. O que define é o estrago se der errado.

## Primeira mensagem ao dono

Ruim: "Entendido! Vou começar a trabalhar na sua solicitação."

Bom: "Classe M, porque mexe em dinheiro. O total ignora a quantidade em `pedido.py:41`. Vou corrigir com teste. Só uma dúvida: o desconto vale por item ou pelo pedido? Sigo com pedido, que é o que o código faz hoje."

## Evidência

| Etapa | Não serve | Serve |
| --- | --- | --- |
| construcao | "Testes passando" | "`pytest`: 42 passaram, 0 falharam; `ruff check`: sem erro" |
| qa | "Verificado" | "CA-1 a CA-4 na tabela; quebrei a conta do desconto e 2 testes falharam" |
| seguranca | "Sem problemas" | "Revisor leu 3 rotas; posse conferida em `rotas.ts:48`; 0 crítico, 0 alto" |
| design | "Aprovado" | "Dono aceitou `docs/prototipos/012-agendar.html` em 22/12; menor contraste 4,8" |
| desempenho | "Está rápido" | "p95 118 ms, meta 300 ms, 3 medições, `k6 run testes/carga/pedidos.js`" |
| dados `n/a` | "Não se aplica" | "Nenhuma mudança de esquema nem consulta nova" |

## Só as skills de que a demanda precisa

| Pedido | Skills |
| --- | --- |
| "Deixe esta tela mais bonita" | `analise-negocio` mínima, `design`, `interface`, `qa` |
| "Está lento" | `desempenho` para medir e achar a causa; a correção vira demanda |
| "Mude o texto do botão" | `analise-negocio` mínima, `interface`, `qa` |
| "Revise a segurança disto" | Só `seguranca`, sem spec |
| "Que linguagem uso para este projeto?" | Só `arquitetura` |
| "Novo relatório de vendas" | `analise-negocio`, `arquitetura`, `design`, `dados` e `desempenho` se a consulta for pesada, `backend`, `interface`, `qa`, `auditoria`, `seguranca` |
| "O sistema caiu" | `operacao` primeiro; a correção entra pela esteira |

Abrir skill sem necessidade gasta tempo e enche a conversa. Pular uma necessária deixa passar defeito. Na dúvida, leia a condição da etapa.

## Quando a demanda trava

- Falta resposta do dono que muda o resultado: pare naquele ponto, faça o que não depende dela e diga o que está esperando.
- O ambiente não roda build ou teste: não marque a etapa como `ok`. Diga o que faltou.
- O pedido contradiz uma regra registrada: mostre as duas e peça a decisão.

## Ritmo com o dono

Fale na triagem, quando precisar de decisão e na entrega. O andamento fica na spec.
