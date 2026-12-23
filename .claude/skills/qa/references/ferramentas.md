# Tipos de teste e ferramentas

## Qual teste usar

| Dúvida | Teste | Quantidade |
| --- | --- | --- |
| A regra calcula certo? | Unidade, sem banco nem rede | Muitos |
| A rota, a permissão e o banco funcionam juntos? | Integração, com banco real em contêiner | Vários por rota |
| O fluxo principal funciona na tela? | Ponta a ponta | Poucos |
| Dois serviços se entendem? | Contrato | Um por operação usada |
| Vale para qualquer entrada? | Propriedade, com dados gerados | Nas regras com muita combinação |
| Os testes pegam defeito? | Mutação | No módulo mais importante |
| Aguenta o volume pedido? | Carga, pela skill `desempenho` | Quando houver requisito com número |

## Por linguagem

| | Unidade e integração | Simular fora | Propriedade | Mutação | Tela |
| --- | --- | --- | --- | --- | --- |
| C# | xUnit, `WebApplicationFactory` | NSubstitute | FsCheck, CsCheck | Stryker.NET | bUnit, Playwright |
| Java | JUnit, MockMvc | Mockito, WireMock | jqwik | PIT | Playwright |
| TypeScript | Vitest | MSW | fast-check | Stryker | Testing Library, Playwright |
| Python | pytest | `responses`, `respx` | Hypothesis | mutmut | Playwright |
| Go | `testing`, `httptest` | servidor de teste | `rapid`, fuzz nativo | Gremlins | |
| PHP | Pest, PHPUnit | Mockery, `Http::fake` | | Infection, Pest | Dusk, Playwright |
| Rust | `cargo test` | `wiremock` | proptest | cargo-mutants | |
| Celular | A da plataforma | | | | Maestro, Patrol, Detox |

Banco real: Testcontainers existe para quase todas.

Use o que o produto já tem. Ferramenta nova só se faltar o tipo de teste de que a demanda precisa.

## Propriedades que servem em quase todo sistema

- Fazer e desfazer volta ao início.
- Repetir a operação não muda o resultado.
- A soma das partes é o total.
- Ler o que foi gravado devolve o mesmo.
- A versão nova dá o mesmo resultado que a antiga.

## Teste por tipo de sistema

| Sistema | Não esqueça |
| --- | --- |
| API | Outro usuário, corpo inválido, paginação no limite |
| Tela | Teclado, largura de celular, resposta lenta, erro |
| Celular | Sem rede, volta do segundo plano, versão antiga, aparelho simples |
| Processamento em lote | Arquivo vazio, repetido, cortado no meio, retomada |
| Dados e modelo | Dado que falta, fora da faixa, resultado comparado a uma linha de base |
| Função com IA | Conjunto fixo de exemplos com resposta esperada, rodado a cada mudança |
