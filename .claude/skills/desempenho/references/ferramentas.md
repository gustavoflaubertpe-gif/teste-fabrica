# Ferramentas de desempenho

Conferido em 22/12/2026. Use primeiro a que o produto já tem.

## Carga

| Ferramenta | Quando |
| --- | --- |
| k6 (2.4) | Padrão. Roteiro em JavaScript, com a meta dentro dele, e serve no CI |
| `oha` | Uma URL só, resposta em segundos |
| Locust | Equipe de Python, cenário complicado |
| `hyperfine` | Programa de linha de comando |

Roteiro de k6 com meta. O comando termina com erro se ela não for atingida:

```js
import http from "k6/http";
import { check } from "k6";

export const options = {
  stages: [
    { duration: "10s", target: 20 },
    { duration: "40s", target: 20 },
    { duration: "10s", target: 0 },
  ],
  thresholds: {
    http_req_duration: ["p(95)<300"],
    http_req_failed: ["rate<0.001"],
    checks: ["rate>0.999"],
  },
};

const cabecalhos = { Authorization: `Bearer ${__ENV.TOKEN}`, "Content-Type": "application/json" };

export default function () {
  const corpo = JSON.stringify({ itens: [{ produto: "Caneta", quantidade: 1, precoCentavos: 250 }] });
  const criado = http.post(`${__ENV.URL}/pedidos`, corpo, { headers: cabecalhos });
  check(criado, { "criou": (r) => r.status === 201 });
}
```

```
k6 run -e URL=http://localhost:3000 -e TOKEN=... testes/carga/pedidos.js
```

## Tipos de teste

| Tipo | Pergunta | Forma |
| --- | --- | --- |
| Fumaça | O roteiro funciona? | 1 usuário, segundos |
| Carga | Aguenta o dia normal e o pico previsto? | Sobe, mantém, desce |
| Estresse | Onde quebra, e como? | Sobe até falhar |
| Pico | E se todos chegarem juntos? | Salto repentino |
| Duração | Vaza memória ou conexão? | Carga normal por horas |

Comece por fumaça e carga. Os outros, quando a spec pedir.

## Perfil por linguagem

| Linguagem | Processador | Memória | Medir uma função |
| --- | --- | --- | --- |
| TypeScript | `node --cpu-prof` | `node --heap-prof` | `vitest bench` |
| Python | `py-spy record`, `cProfile` | `tracemalloc`, memray | `timeit`, pytest-benchmark |
| C# | `dotnet-trace`, `dotnet-counters` | `dotnet-gcdump` | BenchmarkDotNet, em Release |
| Java | Java Flight Recorder | JFR, retrato de heap | JMH |
| Go | `pprof` | `pprof -inuse_space` | `go test -bench` |
| Rust | `samply`, `perf` | DHAT | Criterion |
| PHP | Excimer, Xdebug em modo `profile` | `memory_get_peak_usage` | PHPBench |

O `py-spy` pode não acompanhar a versão mais nova do Python. Nesse caso, use `cProfile`.

## Banco

- PostgreSQL: `EXPLAIN (ANALYZE, BUFFERS)` na consulta; `pg_stat_statements` para achar as que mais somam tempo.
- MySQL: `EXPLAIN ANALYZE` e o registro de consultas lentas. SQL Server: plano real e Query Store.
- A correção é da skill `dados`.

## Tela

Lighthouse no Chrome, em modo celular, ou `npx lighthouse URL`. Rode três vezes: a nota varia. Alvos em `fabrica/padroes/web.md`.

## No CI

Teste de carga em todo PR custa caro e varia com a máquina. Rode a fumaça no PR e a carga por agendamento, ou antes de publicar.
