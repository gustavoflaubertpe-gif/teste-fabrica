# Pipeline por linguagem

Versões das ações conferidas em 22/12/2026. Em repositório sensível, fixe cada ação de terceiro pelo hash do commit.

Todo pipeline começa assim. Troque o final pelos passos da linguagem:

```yaml
name: CI
on:
  pull_request:
  push:
    branches: [main]
permissions:
  contents: read
jobs:
  testes:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
```

C# tem o arquivo pronto em `fabrica/ci/dotnet.yml`.

TypeScript:

```yaml
      - uses: actions/setup-node@v7
        with: { node-version: 26, cache: npm }
      - run: npm ci
      - run: npx tsc --noEmit
      - run: npx biome ci .
      - run: npx vitest run
      - run: npm audit --audit-level=high
```

Python:

```yaml
      - uses: astral-sh/setup-uv@v10.4.2
      - run: uv sync --locked
      - run: uv run ruff check .
      - run: uv run ruff format --check .
      - run: uv run mypy
      - run: uv run pytest
      - run: uv run pip-audit
```

Java:

```yaml
      - uses: actions/setup-java@v6
        with: { distribution: temurin, java-version: 25, cache: maven }
      - run: ./mvnw -B verify
```

Go:

```yaml
      - uses: actions/setup-go@v7
        with: { go-version-file: go.mod }
      - run: test -z "$(gofmt -l .)"
      - run: go vet ./...
      - run: go test -race ./...
      - run: go run golang.org/x/vuln/cmd/govulncheck@latest ./...
```

PHP:

```yaml
      - uses: shivammathur/setup-php@v2
        with: { php-version: "8.5", coverage: none }
      - run: composer install --no-interaction --prefer-dist
      - run: vendor/bin/pint --test
      - run: vendor/bin/phpstan analyse
      - run: vendor/bin/pest
      - run: composer audit
```

Rust:

```yaml
      - run: rustup toolchain install stable --profile minimal --component clippy,rustfmt
      - run: cargo fmt --check
      - run: cargo clippy --locked --all-targets -- -D warnings
      - run: cargo test --locked
```

Outro serviço (GitLab, Azure DevOps, Bitbucket): os comandos são os mesmos, só muda o arquivo.
