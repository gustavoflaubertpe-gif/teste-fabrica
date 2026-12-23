# Padrão Go

Leia antes `comum.md`. Conferido em 22/12/2026.

**Bom para:** serviço de rede, API com muita concorrência, ferramenta de linha de comando, agente de infraestrutura, tudo que ganha com um executável único.
**Ruim para:** tela, domínio muito cheio de regras e variações, análise de dados.

## Base

| Tema | Padrão | Por quê |
| --- | --- | --- |
| Versão | Go 1.27. Cada versão tem suporte até saírem duas mais novas | Atualize a cada seis meses |
| HTTP | `net/http` da biblioteca padrão | As rotas já aceitam método e parâmetro |
| Log | `log/slog` | Estruturado, sem dependência |
| Banco | `pgx`, com `sqlc` para gerar código a partir do SQL | SQL visível e com tipos |
| Lint | golangci-lint | |
| Testes | `testing`, em tabela, com `httptest` | |

## Comandos

| Para | Comando |
| --- | --- |
| Criar | `go mod init exemplo.com/loja` |
| Build | `go build ./...` |
| Lint | `gofmt -l .`, `go vet ./...` e `golangci-lint run` |
| Testes | `go test -race ./...` |
| Vulnerabilidades | `govulncheck ./...` |

## Regra e resultado

```go
var ErrNaoPodeCancelar = errors.New("só pedido aberto pode ser cancelado")

func (p *Pedido) Cancelar() error {
	if p.Situacao != Aberto {
		return ErrNaoPodeCancelar
	}
	p.Situacao = Cancelado
	return nil
}
```

Quem chama compara com `errors.Is`. Ao repassar, acrescente contexto: `fmt.Errorf("cancelar pedido %d: %w", id, err)`.

## Cuidados

- Todo erro é tratado ou devolvido. `_ =` só com motivo.
- `context.Context` é o primeiro parâmetro de tudo que espera, e chega até a consulta.
- `http.DefaultClient` não tem tempo limite. O servidor também precisa de limites de leitura e escrita.
- Toda goroutine tem quem a encerre. Rode os testes com `-race`.
- Interface pequena, declarada por quem usa.
- Código da aplicação em `internal/`. Sem pastas `utils` ou `models`.
- Escrever em mapa nulo derruba o programa. Interface com ponteiro nulo dentro não é igual a `nil`.
- Dinheiro em `int64` de centavos.
