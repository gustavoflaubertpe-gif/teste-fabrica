# O mesmo conceito em cada linguagem

Leia a coluna da linguagem do produto, junto com o arquivo dela em `fabrica/padroes/`.

| Conceito | C# | Java | TypeScript | Python | Go | PHP | Rust |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Dinheiro | `decimal` | `BigDecimal` | centavos inteiros | `Decimal` | centavos em `int64` | centavos ou BCMath | centavos ou `rust_decimal` |
| Instante | `DateTimeOffset` | `Instant` | `Date` em UTC, ou Temporal | `datetime` com `UTC` | `time.Time` | `DateTimeImmutable` | `jiff` ou `chrono` |
| Relógio no teste | `TimeProvider` | `Clock` | função recebida | função recebida | função recebida | `ClockInterface` | função recebida |
| Dado imutável | `record` | `record` | `Readonly<>` | `dataclass(frozen=True)` | estrutura por valor | `readonly class` | padrão |
| Estados fechados | `enum` | `enum`, `sealed` | união de textos | `StrEnum` | constantes com tipo | `enum` | `enum` |
| Erro de negócio | `Resultado<T>` | exceção própria | união com `ok` | exceção própria | `error` com `errors.Is` | exceção própria | `Result` |
| Validar entrada | DataAnnotations | Jakarta Validation | Zod | Pydantic | função própria | Form Request | `validator`, tipos |
| Cancelar espera | `CancellationToken` | tempo limite do cliente | `AbortSignal` | `asyncio.timeout` | `context.Context` | tempo limite do cliente | `tokio::time::timeout` |
| Valor secreto aleatório | `RandomNumberGenerator` | `SecureRandom` | `crypto.randomBytes` | `secrets` | `crypto/rand` | `random_bytes` | `getrandom` |
| Segundo plano | `BackgroundService`, Hangfire | `@Scheduled`, JobRunr | BullMQ | Celery, Django Tasks | goroutine controlada, River | filas do Laravel | tarefa do tokio |

## Operação que chega em dobro

1. Quem chama manda um identificador da operação.
2. Grave o identificador com restrição `unique`, na mesma transação do efeito.
3. Se já existe, devolva o resultado guardado.

## Repetição de chamada externa

- Só em falha passageira: tempo esgotado, 429, 502, 503 e 504. Nunca em 400.
- Espera crescente, com variação aleatória e limite de tentativas.
- Se o serviço está fora, pare de insistir por um tempo e responda com alternativa ou erro claro.

## Cache

Antes: a consulta foi medida e o índice existe? Depois decida o que invalida, por quanto tempo o dado pode estar velho e o que ocorre quando muita gente pede o mesmo item vencido. Resposta de um usuário nunca é guardada em chave compartilhada.

## Webhook recebido

Confira a assinatura sobre o corpo original, recuse data antiga, grave, responda rápido e processe depois. Trate repetição e ordem trocada.

## Arquivo enviado

Limite tamanho, confira o conteúdo e não só a extensão, gere o nome, guarde fora da pasta pública e entregue com o tipo certo.
