# Guia de arquitetura

## Decidir o tamanho da solução

Antes de incluir uma peça nova, complete: "sem isto, o requisito X falha porque Y". Se não der para completar com um número ou um critério de aceite, a peça sai.

| Tentação | Pergunta | Normalmente basta |
| --- | --- | --- |
| Microsserviço | Quem precisa publicar separado? | Um módulo no mesmo sistema |
| Fila | O usuário pode esperar? O que se perde se cair? | Tabela de pendências e tarefa em segundo plano |
| Cache | Qual consulta, medida em quanto? | Índice |
| Repositório genérico | Que troca de banco está prevista? | Interface com os métodos que o caso de uso precisa |

## Contrato ruim e bom

Ruim: "`POST /cancelar` cancela o pedido e retorna sucesso ou erro."

Bom:

| Rota | Quem | Entrada | Sucesso | Erros |
| --- | --- | --- | --- | --- |
| `POST /pedidos/{id}/cancelamento` | Dono do pedido | nenhuma | 204 | 401 sem login; 404 inexistente ou de outro cliente; 409 `pedido.nao_pode_cancelar` |

## ADR

Alternativa real é a que você defenderia em outra situação. "Não fazer nada" conta quando for viável. A consequência ruim da escolha precisa aparecer: ADR sem desvantagem está incompleto.

Título ruim: "Banco de dados". Título bom: "Guardar anexos no armazenamento de objetos, e não no PostgreSQL".

## Falha

Para cada chamada externa ou passo que grava, responda:

- Quanto tempo espera?
- Pode repetir sem efeito em dobro?
- Se cair entre um passo e outro, em que estado fica e quem conserta?
- O que o usuário vê?

## Conferência

- [ ] Todo critério de aceite tem um caminho na solução.
- [ ] Contrato com permissão e erros, não só o caso de sucesso.
- [ ] Contrato antigo continua funcionando, ou a quebra está aceita.
- [ ] Requisito de qualidade com número.
- [ ] Dá para reverter.
