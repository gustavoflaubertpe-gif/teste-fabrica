# Padrão Java

Leia antes `comum.md`. Conferido em 22/12/2026.

**Bom para:** sistema corporativo de vida longa, integração com muitos sistemas, banco e seguro, alto volume, equipe grande.
**Ruim para:** script, protótipo de um dia, função que precisa iniciar em milissegundos sem compilação nativa.

## Base

| Tema | Padrão | Por quê |
| --- | --- | --- |
| Versão | Java 25 LTS. O 21 LTS também serve | Só LTS em produção |
| Framework | Spring Boot 4.2, suporte aberto até dezembro de 2027 | Ecossistema maior. A versão troca todo ano, então planeje a atualização |
| Build | Maven, com o wrapper no repositório | Previsível. Gradle se o produto já usa |
| Banco | Spring Data JPA; jOOQ ou JDBC em consulta complexa. Migração com Flyway | |
| Testes | JUnit, AssertJ e Testcontainers | Banco real no teste |
| Formato | Spotless com google-java-format | |

## Comandos

| Para | Comando |
| --- | --- |
| Criar | [start.spring.io](https://start.spring.io) |
| Build e testes | `./mvnw verify` |
| Lint | `./mvnw spotless:check` |
| Vulnerabilidades | OWASP Dependency-Check ou o Dependabot do GitHub |

## Regra e resultado

```java
public void cancelar() {
    if (situacao != Situacao.ABERTO) {
        throw new NaoPodeCancelar();
    }
    situacao = Situacao.CANCELADO;
}
```

Um `@RestControllerAdvice` converte a exceção de negócio em `ProblemDetail`. Busca devolve `Optional`, e `ResponseEntity.of(...)` transforma vazio em 404.

## Cuidados

- `BigDecimal` a partir de texto, comparado com `compareTo`. `equals` diferencia 2.0 de 2.00.
- `Instant` para instante, `LocalDate` para dia. Nunca `Date`.
- `record` para dado; entidade JPA não sai pela API.
- Injeção pelo construtor. Campo com `@Autowired` só em teste.
- `@Transactional` não funciona em chamada dentro da mesma classe, nem desfaz em exceção verificada por padrão.
- N+1 no JPA: busque com `join fetch` ou `@EntityGraph`, e confira o SQL.
- Threads virtuais resolvem espera, não cálculo.
- Nunca desserialize objeto Java vindo de fora.
- `==` entre objetos compara referência.
