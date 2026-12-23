# Guia de documentação

## Ruim e bom

Ruim: "O sistema possui uma API robusta para gerenciamento de pedidos."

Bom: "`POST /pedidos/{id}/cancelamento` cancela um pedido aberto. Responde 409 se ele já foi enviado."

## README

Quem chega precisa conseguir rodar em poucos minutos. Nesta ordem: o que é, em duas frases; o que instalar antes; comandos para rodar; comandos para testar; onde está o resto.

Teste seguindo o próprio texto em uma cópia limpa do repositório.

## Histórico de mudanças

Ruim: "Refatorado o serviço de pedidos e ajustado o método de cancelar."

Bom:

```
## 1.4.0 - 2026-12-22
### Adicionado
- Cancelamento de pedido aberto pelo próprio cliente.
### Corrigido
- O total agora considera a quantidade de cada item. Pedidos antigos mostram o valor certo ao serem consultados.
```

Mudança que obriga alguém a agir vem primeiro e diz o que fazer.

## Manual

Título pela tarefa: "Cancelar um pedido", não "Módulo de cancelamento". Um passo por linha, com o nome exato do botão. Diga o que aparece quando dá certo.

## Conferência

- [ ] Todo comando e exemplo foi executado, ou está dito que não foi.
- [ ] Nome de rota, botão e opção igual ao do sistema.
- [ ] Informação em um lugar só, com link nos outros.
- [ ] Documento que deixou de valer foi corrigido ou removido.
