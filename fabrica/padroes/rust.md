# Padrão Rust

Leia antes `comum.md`. Conferido em 22/12/2026.

**Bom para:** motor de banco, compilador, codec, sistema embarcado, extensão rápida para outra linguagem, WebAssembly, serviço em que pausa de memória não é aceitável.
**Ruim para:** cadastro comum, protótipo, equipe sem tempo para aprender. O custo de escrever é maior, e só se paga quando desempenho ou segurança de memória são requisito.

## Base

| Tema | Padrão | Por quê |
| --- | --- | --- |
| Versão | Estável atual (1.100 na conferência), fixada em `rust-toolchain.toml` | Sai uma a cada seis semanas |
| API | axum sobre tokio | |
| Banco | sqlx, com consulta conferida na compilação | |
| Erros | `thiserror` em biblioteca, `anyhow` no programa final | Quem usa a biblioteca precisa distinguir o erro |
| Testes | `cargo test`; `proptest` para propriedades | |

## Comandos

| Para | Comando |
| --- | --- |
| Criar | `cargo new loja` |
| Build | `cargo build --locked` |
| Lint | `cargo fmt --check` e `cargo clippy --all-targets -- -D warnings` |
| Testes | `cargo test` |
| Vulnerabilidades | `cargo audit` |

## Regra e resultado

```rust
pub fn cancelar(&mut self) -> Result<(), Erro> {
    if self.situacao != Situacao::Aberto {
        return Err(Erro::NaoPodeCancelar);
    }
    self.situacao = Situacao::Cancelado;
    Ok(())
}
```

## Cuidados

- `unwrap` e `expect` só em teste ou onde a falha é impossível, com o motivo escrito.
- `unsafe` isolado em módulo pequeno, com comentário `SAFETY` e teste no Miri.
- Trava comum não atravessa `.await`.
- Conta com valor externo usa `checked_`, porque em versão final o estouro dá a volta em silêncio.
- `clone` para resolver o verificador de empréstimo costuma esconder desenho ruim. Em código comum, é aceitável.
- `as` corta valor sem avisar. Use `try_from`.
