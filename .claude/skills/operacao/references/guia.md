# Guia de operação

## Plano ruim e bom

Ruim: "Fazer deploy. Se der problema, voltar."

Bom:

```
Antes: PR integrado, CI verde, backup de hoje restaurado em teste às 14h.
1. Aplicar a migração 012 (só adiciona coluna, menos de 1 s em teste com 2 milhões de linhas).
2. Publicar a versão 1.4.0.
3. Conferir: GET /saude responde 200; criar e cancelar um pedido de teste.
Reverter se: /saude falhar por 2 minutos, ou erros 5xx passarem de 1% em 10 minutos.
Como: publicar a 1.3.2. A migração fica, porque a versão antiga ignora a coluna. Tempo: 5 minutos.
Quem autoriza: dono, em 22/12, para esta versão.
```

## O que medir

Para cada serviço: quantidade de requisições, taxa de erro, tempo de resposta no percentil 95 e o recurso que acaba primeiro (conexões, disco, memória). Para o negócio, um número que prova que funciona, como pedidos por hora.

Alerta bom acorda alguém para agir. Se a pessoa não teria o que fazer, é gráfico, não alerta.

## Pipeline mínimo

Em todo PR: restaurar, compilar, lint, testes, vulnerabilidade de dependência. O artefato testado é o mesmo que vai para produção. Segredo vem do cofre da plataforma. Exemplos por linguagem em `ci.md`, nesta pasta.

## Incidente

Mensagem boa: "Desde 14h10 ninguém consegue finalizar pedido. Consultas funcionam. Começou 3 minutos depois da versão 1.4.0. Recomendo voltar para a 1.3.2 agora, leva 5 minutos. Autoriza?"

Na linha do tempo, separe:

- Fato: "14h10, primeira resposta 500 em `/pedidos`, no log."
- Hipótese: "A migração pode ter travado a tabela. Falta conferir."

Ação de prevenção boa muda o sistema: teste, alerta, limite. "Tomar mais cuidado" não conta.

## Conferência

- [ ] Autorização do dono para esta ação.
- [ ] Sinal de reversão com número.
- [ ] Reversão testada, ou dito que não foi.
- [ ] Saúde e fluxo principal conferidos depois.
- [ ] Nenhum segredo no plano nem no log.
