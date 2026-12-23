# Escolher o banco

Sistema que já tem banco continua nele. Em projeto novo, comece por um banco relacional e só saia com motivo medido.

| Necessidade | Escolha | Por quê |
| --- | --- | --- |
| Sistema comum | PostgreSQL | Completo, aberto, cobre também documento, busca e fila simples |
| Hospedagem que só oferece MySQL, WordPress | MySQL ou MariaDB | Compatível com o ambiente |
| Empresa já licenciada em Microsoft | SQL Server | Aproveita suporte e ferramentas |
| Aplicativo, programa local, um usuário, teste | SQLite | Um arquivo, sem servidor |
| Documento de forma muito variável, lido inteiro | MongoDB, ou `jsonb` no PostgreSQL | Evita dezenas de tabelas. Teste `jsonb` antes |
| Sessão, contador, cache | Redis ou Valkey | Memória, com expiração. Não é a fonte da verdade |
| Relatório sobre muitos milhões de linhas | ClickHouse, BigQuery ou DuckDB | Lê por coluna |
| Medição ao longo do tempo | TimescaleDB, sobre PostgreSQL | Partição e resumo automáticos |
| Busca com relevância e erro de digitação | OpenSearch, Meilisearch | Depois que a busca do banco não atender |
| Busca por semelhança, para IA | pgvector | Banco próprio só com volume que justifique |
| Relações em muitos níveis | Consulta recursiva no relacional; Neo4j se isso for o centro do produto | |
| Uso global com volume enorme e acesso por chave | DynamoDB, Cassandra | Exige conhecer todas as consultas antes |

Cada banco a mais traz outro backup, outra atualização e dado repetido que pode divergir.

## Acesso a partir do código

| Jeito | Use quando |
| --- | --- |
| ORM | Cadastro e regra comum. Confira o SQL que ele gera |
| Construtor de consultas ou SQL com tipos | Consulta complexa, relatório |
| Procedure | Produto já usa, ou o processamento fica muito mais perto do dado |

| Linguagem | ORM | Mais perto do SQL | Migração |
| --- | --- | --- | --- |
| C# | EF Core | Dapper | EF Core |
| Java | JPA, Hibernate | jOOQ, JDBC | Flyway, Liquibase |
| Python | SQLAlchemy, Django | psycopg | Alembic, Django |
| TypeScript | Prisma, Drizzle | Kysely, `pg` | A do próprio ORM |
| Go | (costume é evitar) | sqlc, pgx | goose, golang-migrate |
| PHP | Eloquent, Doctrine | PDO | Laravel, Doctrine |
| Rust | Diesel, SeaORM | sqlx | sqlx |
