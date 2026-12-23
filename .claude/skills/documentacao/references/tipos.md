# Tipos de documento

Escolha pela pergunta de quem lê. Misturar tipos é o que deixa o documento longo e inútil.

| A pessoa quer | Documento | Forma |
| --- | --- | --- |
| Aprender começando do zero | Tutorial | Passos que sempre funcionam, com resultado visível |
| Resolver uma tarefa | Guia | Passos diretos, sem teoria |
| Consultar um detalhe | Referência | Completa, seca, na ordem do sistema |
| Entender o porquê | Explicação, ADR | Texto com contexto e escolhas |
| Agir numa falha | Roteiro de operação | Sintoma, verificação, ação, quem chamar |

## API

Gere do código sempre que der, para não divergir.

| Plataforma | OpenAPI |
| --- | --- |
| ASP.NET Core | `Microsoft.AspNetCore.OpenApi` |
| Spring Boot | springdoc-openapi |
| FastAPI | já incluso |
| Django | drf-spectacular |
| Fastify, NestJS | `@fastify/swagger`, `@nestjs/swagger` |
| Laravel | Scramble |
| Go | escrever o contrato e gerar o código com `oapi-codegen` |

Confira no resultado: descrição de cada campo que não é óbvio, todos os erros e um exemplo real.

## Comentário no código

Explique por que algo estranho está ali, com o link ou a regra. O que o código faz, o nome já diz. Biblioteca pública documenta cada item exportado no formato da linguagem: XML em C#, Javadoc, TSDoc, docstring, godoc, PHPDoc, rustdoc.

## Roteiro de operação

```
Sintoma: pedidos parados em "aguardando pagamento".
Verificar: a fila de webhooks tem itens com mais de 5 minutos?
Se sim: reinicie o serviço `pagamentos`. Os itens são reprocessados sem cobrar de novo.
Se não: confira o painel de situação do fornecedor.
Não resolveu em 15 minutos: avise o dono.
```

## Escrita

Frase curta, ordem direta, verbo no lugar de substantivo. Sem "simplesmente" e "basta": quem está lendo não achou simples. Termo técnico explicado na primeira vez, se o público não for técnico.
