# Guia de desempenho

## Meta ruim e boa

Ruim: "O sistema precisa ser rápido."

Bom: "A lista de pedidos responde em até 300 ms no percentil 95, com 50 pessoas ao mesmo tempo e 500 mil pedidos no banco. Erros abaixo de 0,1%."

Sem número do dono, proponha a partir do uso: "São 200 pedidos por dia, quase todos entre 11h e 14h. Uso como meta 5 requisições por segundo, umas 20 vezes o seu pico. Serve?"

| Situação | Ponto de partida |
| --- | --- |
| Tela depois de um clique | Até 200 ms para reagir, 1 s para o resultado |
| API de leitura | p95 até 300 ms |
| API de gravação | p95 até 500 ms |
| Relatório pesado | Tarefa em segundo plano, com aviso quando terminar |
| Página pública | LCP até 2,5 s em celular médio |

## Relatório ruim e bom

Ruim: "Otimizei a consulta e ficou bem mais rápido."

Bom:

```
Operação: GET /pedidos, 50 usuários por 1 minuto, 500 mil pedidos, banco local em contêiner.

| | Meta | Antes | Depois |
| p95 | 300 ms | 2.140 ms | 118 ms |
| Requisições por segundo | 40 | 21 | 390 |
| Erros | < 0,1% | 0% | 0% |

Causa: uma consulta por pedido para buscar itens, em `repositorio.py:42` (51 consultas por página).
Variação entre 3 medições: até 6%.
Repetir: k6 run testes/carga/pedidos.js
```

## Onde procurar primeiro

| Sinal | Causa provável | Como confirmar |
| --- | --- | --- |
| Lento com muitos registros, processador baixo | Falta índice, ou lê a tabela toda | Plano de execução |
| Muitas consultas por requisição | Busca dentro de laço (N+1) | Contar consultas no log |
| Piora com mais usuários, processador baixo | Fila por conexão, trava ou serviço externo | Tempo de espera por conexão |
| Processador em 100% | Cálculo, serialização, expressão regular | Perfil de processador |
| Memória só cresce | Lista sem limite, cache sem prazo, ouvinte esquecido | Retrato da memória em dois momentos |
| Primeira chamada lenta | Partida a frio, conexão nova | Separar aquecimento da medição |
| Lento só no celular do cliente | Imagem grande, JavaScript demais | Lighthouse e aba de rede |

## Enganos comuns

- Medir em modo de depuração, ou com o log no máximo.
- Gerador de carga na mesma máquina, disputando processador com o sistema. Se for assim, diga.
- Carga repetindo sempre o mesmo registro: tudo sai do cache.
- Contar resposta de erro como resposta rápida.
- Comparar números de máquinas diferentes.

## Conferência

- [ ] Meta com operação, tempo e volume.
- [ ] Dados em volume parecido com o real.
- [ ] Antes e depois medidos do mesmo jeito, três vezes.
- [ ] Causa provada por ferramenta, com arquivo e linha.
- [ ] Respostas conferidas, não só o tempo.
- [ ] Roteiro guardado e comando escrito.
