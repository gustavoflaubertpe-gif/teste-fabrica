# PostgreSQL

Versão para projeto novo: 18, suporte até novembro de 2030. A 19 é a mais nova, e a 14 já saiu de suporte. Conferido em 22/12/2026.

## Esquema

- Nomes em minúsculas com sublinhado. Tabela no plural, coluna no singular: `pedidos.cliente_id`.
- Chave `uuid` versão 7 (`uuidv7()`, a partir da versão 18) quando o id aparece fora do sistema; `bigint` identity no que é só interno.
- `numeric(18,2)` para dinheiro, `timestamptz` para instante, `date` para dia.
- `not null` por padrão. Coluna que aceita nulo tem significado para o nulo.
- Regra que o banco garante fica no banco: chave estrangeira, `unique`, `check`.
- Situação em texto com lista fechada, para o dado ser legível fora do sistema.
- Índice nas chaves estrangeiras usadas em busca. Índice composto segue a ordem do filtro.

## Migração

- Versionada, na ferramenta do produto, e lida linha por linha antes de aceitar. Migração já publicada não é editada.
- Em produção, roda como passo da publicação, não na partida da aplicação.
- Em tabela grande: `create index concurrently`, `lock_timeout` curto, preenchimento em lotes.
- Trocar ou remover coluna leva mais de uma publicação: adicionar, copiar, passar a ler da nova, remover.

| Mudança | Cuidado |
| --- | --- |
| Coluna nova obrigatória | Com valor padrão constante, ou nula, preenchida e só então `not null` |
| Restrição em tabela com dados | `not valid` e depois `validate constraint` |
| Renomear | O código antigo quebra. Trate como adicionar e remover |

## Além de tabelas

O PostgreSQL costuma dispensar outro serviço no começo:

| Necessidade | Recurso |
| --- | --- |
| Documento flexível | `jsonb` com índice GIN |
| Busca em texto | `tsvector`, `pg_trgm` |
| Fila simples | `for update skip locked` |
| Mapa e distância | PostGIS |
| Busca por semelhança, para IA | pgvector |

## Operação

- Usuário da aplicação sem permissão de alterar esquema. Migração usa outro usuário.
- Consulta lenta: `explain (analyze, buffers)` antes e depois, com volume parecido com o real.
- Backup com restauração testada, em data registrada.
