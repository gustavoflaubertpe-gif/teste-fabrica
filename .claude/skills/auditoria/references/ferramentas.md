# Medir em cada linguagem

| | Lint e complexidade | Código morto | Cobertura | Licenças |
| --- | --- | --- | --- | --- |
| C# | Analisadores do .NET, `dotnet format` | IDE0051, IDE0060 | `dotnet-coverage`, Coverlet | `nuget-license` |
| Java | SpotBugs, PMD, Checkstyle | PMD | JaCoCo | License Maven Plugin |
| TypeScript | Biome ou ESLint | Knip | Vitest com V8 | `license-checker-rseidelsohn` |
| Python | Ruff (`C901` para complexidade) | Vulture | `pytest-cov` | `pip-licenses` |
| Go | golangci-lint (`gocyclo`, `unused`) | `deadcode` | `go test -cover` | `go-licenses` |
| PHP | PHPStan, PHPMD | `composer-unused` | Pest com PCOV | `composer licenses` |
| Rust | Clippy | aviso do compilador | `cargo llvm-cov` | `cargo deny` |

Duplicação em qualquer uma: `jscpd`. Use primeiro o que o produto já tem, e não instale ferramenta sem dizer.

## Ler os números

- Cobertura alta não prova teste bom. Cobertura zero em regra de dinheiro prova que falta.
- Complexidade acima de 10 numa função pede leitura. Não pede refatoração automática.
- Olhe a tendência e a área alterada, não a média do sistema.
- Arquivo que muda em toda demanda e é complexo é a dívida que mais custa: `git log --format= --name-only | sort | uniq -c | sort -rn | head`.

## Licenças

| Licença | Em produto fechado |
| --- | --- |
| MIT, BSD, Apache 2.0, ISC | Pode, mantendo os avisos |
| MPL 2.0, LGPL | Em geral pode, com condições. Diga ao dono |
| GPL, AGPL | Pode obrigar a abrir o código. Bloqueia até o dono decidir |
| Sem licença, uso não comercial, BUSL e parecidas | Bloqueia até o dono decidir |

Isto orienta, não é parecer jurídico.

## Dependência nova

Pergunte: dá para fazer com a biblioteca padrão em poucas linhas? Tem versão no último ano? Quantas pessoas mantêm? Quantas outras ela traz? O nome está exatamente certo?

## Sinais por linguagem de que se escreveu com sotaque de outra

- Python com classe de um método só e `get`/`set` para tudo.
- Go com pastas `controllers` e interface para cada estrutura.
- TypeScript com `any`, ou hierarquia de classes onde uma função basta.
- Java com `Utils` estático guardando a regra de negócio.
- C# com interface para cada classe interna.
- PHP com a regra toda no controller.
