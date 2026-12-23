# Cuidados por banco

O que muda em relação a `postgres.md`. Conferido em 22/12/2026.

## MySQL e MariaDB

- MySQL 9.7 ou 8.4, as versões LTS. A 8.0 saiu de suporte em abril de 2026.
- `utf8mb4` sempre. O `utf8` antigo não guarda emoji.
- Motor InnoDB. Modo estrito ligado, ou valor inválido é cortado sem erro.
- Comando que altera tabela confirma a transação aberta. Migração que falha no meio não volta sozinha: um passo por migração.
- Isolamento padrão é `repeatable read`, com travas de intervalo que causam impasse em inserção concorrente.
- `datetime` não guarda fuso. Padronize em UTC.

## SQL Server

- `datetimeoffset` ou `datetime2`, não `datetime`. `nvarchar` para texto com acento.
- Ligue `read committed snapshot` para leitura não travar escrita, depois de avaliar o efeito em sistema existente.
- Evite `nolock`: ele lê dado não confirmado e até linha repetida.
- Parâmetro com tipo diferente da coluna impede o índice.
- Procedure existente é regra de negócio. Trate como legado antes de mexer.

## SQLite

- Ligue `foreign_keys` em cada conexão. Vem desligado.
- Modo WAL para ler durante a escrita. Só uma escrita por vez.
- Tabela `strict`, ou a coluna aceita qualquer tipo.
- Não coloque o arquivo em pasta de rede.
- Backup por `vacuum into` ou API de backup, não copiando o arquivo em uso.

## MongoDB

- Modele pela consulta. Junto o que é lido junto; separado o que cresce sem limite.
- Validação de esquema ligada na coleção.
- Transação existe, mas se for regra em todo fluxo, o relacional era a escolha.
- Consulta montada com objeto vindo do usuário permite injeção por operador.

## Redis e Valkey

- Toda chave de cache com expiração.
- Defina o limite de memória e o que descartar.
- Se perder tudo agora, o sistema continua certo? Se não, o dado está no lugar errado.
- `keys` trava o servidor. Use `scan`.
