# Estilos de arquitetura

| Estilo | Use quando | Evite quando | Custo que aparece depois |
| --- | --- | --- | --- |
| Um sistema dividido em módulos | É o ponto de partida de quase tudo | Partes precisam publicar em ritmos muito diferentes | Sem disciplina, os módulos se misturam |
| Camadas com domínio isolado | Há regra de negócio de verdade | É só cadastro | Mais arquivos |
| Cadastro direto pelo framework | Pouca regra | As regras começam a crescer nas telas | Migrar a regra depois |
| Microsserviços | Várias equipes, partes com escala ou ciclo próprios | Uma equipe pequena | Rede que falha, transação distribuída, operação pesada |
| Eventos e fila | Trabalho pode ser feito depois, vários interessados no mesmo fato | Quem pediu precisa da resposta agora | Ordem, repetição, rastreio difícil |
| Funções na nuvem | Uso irregular, tarefa curta | Processo longo, latência estável exigida | Partida fria, dependência do fornecedor |
| CQRS e registro de eventos | Auditoria total ou leitura muito diferente da escrita | Cadastro comum | Complexidade permanente |

## Limite entre módulos

- Cada módulo é dono dos seus dados. Outro módulo pede por uma interface, não lê a tabela.
- Dependência em ciclo mostra que o limite está errado.
- Se dois módulos sempre mudam juntos, talvez sejam um.

## Consistência entre partes

- Gravar no banco e publicar mensagem: grave a mensagem na mesma transação e envie depois (outbox).
- Quem recebe trata repetição, guardando o identificador já processado.
- Processo em vários passos define como desfazer cada um.

## Requisito de qualidade com número

| Vago | Verificável |
| --- | --- |
| Rápido | 95% das consultas em até 300 ms, com 50 pessoas ao mesmo tempo |
| Sempre no ar | 99,5% no mês, cerca de 3 horas e meia fora |
| Escalável | De 100 para 1.000 pedidos por dia sem mudar o desenho |
| Seguro | Só o dono e o administrador leem o pedido |
| Não perder dado | No máximo 15 minutos perdidos, sistema de volta em 2 horas |

## Diagrama

Mermaid na spec ou no ADR, no nível que responde à dúvida: quem usa e com quem fala (contexto), que programas existem (contêineres). Diagrama de classe raramente ajuda.
