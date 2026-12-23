# Padrão C# e .NET

Leia antes `comum.md`. Conferido em 22/12/2026.

**Bom para:** sistema de gestão, API corporativa, aplicação Windows, jogos com Unity, equipe que quer uma linguagem só do banco à tela.
**Ruim para:** aprendizado de máquina, script curto, equipe que já domina outra plataforma.

O pacote traz um projeto que segue tudo isto e compila: `referencia-dotnet/`. Crie um produto novo a partir dele com `python fabrica/fabrica.py novo PASTA --nome Produto`.

## Base

| Tema | Padrão | Motivo |
| --- | --- | --- |
| Versão | .NET 10 (LTS), suporte até novembro de 2028 | O .NET 11 é STS e termina na mesma data. O 8 e o 9 saíram de suporte em novembro de 2026 |
| Compilação | `Nullable` ligado, avisos como erro, `AnalysisLevel` em `latest-recommended` | O compilador pega o que a revisão esquece |
| Pacotes | Versões em `Directory.Packages.props`, auditoria do NuGet ligada | Uma versão só, e dependência vulnerável quebra o build |
| Estilo | `.editorconfig` e `dotnet format` | Estilo não se discute em revisão |

Antes de adotar versão nova, confira a [política de suporte](https://dotnet.microsoft.com/platform/support/policy/dotnet-core). Se não puder conferir, diga.

## Comandos

| Para | Comando |
| --- | --- |
| Instalar | `dotnet restore` e `dotnet tool restore` |
| Build | `dotnet build` |
| Lint | `dotnet format --verify-no-changes` |
| Testes | `dotnet test` (os de integração precisam do Docker rodando) |
| Vulnerabilidades | `dotnet package list --vulnerable --include-transitive` |

## Estrutura

```
src/
  Produto.Dominio/     regras de negócio; não referencia nenhum outro projeto
  Produto.Aplicacao/   casos de uso e interfaces do que é externo; referencia Dominio
  Produto.Infra/       banco e serviços externos; referencia Aplicacao
  Produto.Api/         rotas, autenticação, configuração; referencia Infra
testes/
  Produto.Testes.Unidade/      domínio, sem banco nem rede
  Produto.Testes.Integracao/   API inteira contra PostgreSQL em contêiner
```

- A dependência aponta sempre para o domínio. Regra de negócio não conhece HTTP nem banco.
- Dentro de cada projeto, organize por assunto (`Pedidos/`), não por tipo (`Services/`, `Models/`).
- Ferramenta pequena ou serviço com uma única responsabilidade pode ser um projeto só. Registre a escolha na spec.
- Interface só para o que é externo (banco, relógio, serviço) ou tem mais de uma implementação. Interface com uma implementação interna é ruído.
- Não use MediatR, AutoMapper ou repositório genérico por costume. Cada um precisa de um problema que o justifique.

## Nomes

Domínio em português, como o dono fala: `Pedido`, `Cancelar`. Sufixo técnico comum da plataforma continua: `Async`. Classe, método e propriedade em `PascalCase`; parâmetro e variável em `camelCase`; campo privado em `_camelCase`; interface com `I`. Um tipo público por arquivo.

## Erros

- Falha esperada de negócio devolve `Resultado<T>` com um `Erro` de código estável, como `pedido.nao_encontrado`.
- Exceção é para o inesperado. Não use exceção como desvio de fluxo.
- Só capture o que você sabe tratar. `catch (Exception)` só na borda do processo, com log.
- A API responde erro em `ProblemDetails`, com o campo `codigo`. Nunca devolva rastro de pilha.

Ruim, porque esconde a falha e quem chama acha que deu certo:

```csharp
try { await pedidos.SalvarAsync(ct); }
catch (Exception ex) { Console.WriteLine(ex.Message); }
```

Bom, porque o erro previsto vira resposta e o imprevisto sobe:

```csharp
if (pedido.Cancelar() is { } erro)
{
    return erro;
}
await pedidos.SalvarAsync(ct);
```

## Código

- Assíncrono de ponta a ponta. Nunca `.Result`, `.Wait()` ou `async void`. Toda operação de entrada e saída recebe e repassa `CancellationToken`.
- Dinheiro em `decimal`. Nunca `double` ou `float`.
- Instante em `DateTimeOffset`, em UTC, obtido de `TimeProvider`. Nunca `DateTime.Now` em regra de negócio.
- Objeto de domínio nasce válido: construtor privado, método de criação que confere a regra, coleção exposta só para leitura.
- Dado que só transporta valor é `record`.
- `HttpClient` vem de `IHttpClientFactory`, com tempo limite. Repetição automática só em operação que pode ser repetida.
- Log por `LoggerMessage`, com campos nomeados. Sem senha, token nem dado pessoal.
- Configuração tipada e validada na partida (`ValidateOnStart`). Segredo em `dotnet user-secrets` no desenvolvimento e em cofre ou variável de ambiente em produção.

## API

- Minimal API agrupada por assunto. Requisição e resposta têm tipos próprios; entidade não sai pela API.
- Caminho no plural e em minúsculas: `/pedidos/{id}`. Ação que não é cadastro vira substantivo: `POST /pedidos/{id}/cancelamento`.

- Toda rota exige login por padrão. A pública declara `AllowAnonymous`.
- A posse entra na consulta: busque por `id` e dono juntos.
- Lista sempre paginada, com limite máximo.
- `POST` que cobra ou cria algo caro aceita `Idempotency-Key`.

## Testes

- xUnit v3. Nome diz situação e resultado: `Cancelar_duas_vezes_responde_409`.
- Regra de negócio: teste de unidade, sem simular nada.
- Rota, banco e permissão: teste de integração com `WebApplicationFactory` e PostgreSQL real (Testcontainers). Não use o provedor em memória do EF, porque ele aceita o que o banco recusa.
- Toda rota com dono tem um teste com outro usuário.
- Relógio de teste é `FakeTimeProvider` ou data fixa. Nunca `Thread.Sleep`.
- Simule só o que está fora do seu controle, como gateway de pagamento.

## EF Core

- Um `IEntityTypeConfiguration` por entidade, na Infra. Nada de anotação de banco no domínio.
- Leitura sem alteração usa `AsNoTracking` e projeta direto para o tipo de resposta.
- Cuidado com consulta dentro de laço (N+1). Confira o SQL gerado no log.
- SQL à mão com `FromSql` interpolado, que vira parâmetro. Nunca `FromSqlRaw` com texto concatenado.
- `SaveChangesAsync` já é uma transação. Abra uma explícita só quando houver mais de um.
- Registro que duas pessoas alteram usa controle otimista. No PostgreSQL, `xmin` com `IsRowVersion`.
- Migração com `dotnet ef migrations add Nome`, lida linha por linha. Em produção, aplique por script (`dotnet ef migrations script --idempotent`), não na partida da aplicação.
