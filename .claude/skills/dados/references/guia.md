# Guia de dados

## Modelo

- O que identifica este registro para o negócio? Isso vira `unique`, além da chave.
- O que não pode existir sem o quê? Vira chave estrangeira, com o efeito da exclusão decidido.
- O valor pode mudar depois? Preço no pedido é copiado na hora da compra, não lido do cadastro.
- Precisa saber quem mudou e quando? Guarde o histórico desde o começo.

## Migração ruim e boa

Pedido: trocar `nome` por `primeiro_nome` e `sobrenome`.

Ruim, em um passo só: o código antigo quebra durante a publicação e não há volta.

```sql
alter table clientes add primeiro_nome text not null, add sobrenome text not null;
alter table clientes drop column nome;
```

Bom, em entregas separadas:

1. Adicionar as colunas novas aceitando nulo. O código passa a gravar nas duas formas.
2. Preencher o que já existe, em lotes, e conferir a contagem. Decidir com o dono o que fazer com nome de uma palavra só.
3. O código passa a ler das novas.
4. Tornar `not null` e, em outra entrega, remover `nome`.

## Teste de ida e volta

1. Restaure uma cópia anonimizada ou gere dados com casos estranhos: nulo, vazio, duplicado, acento, valor máximo.
2. Anote contagem e somas das colunas de valor.
3. Rode a ida e confira a contagem, as somas e as restrições.
4. Rode a volta e confira de novo. Rode a ida outra vez.
5. Registre tempo e travas em tabela grande.

## Consulta lenta

Registre o plano antes, a mudança e o plano depois. Uma mudança por vez. Olhe a diferença entre linhas estimadas e reais: se for grande, atualize a estatística antes de criar índice.

## Conferência

- [ ] Restrição no banco para cada regra que ele consegue garantir.
- [ ] Ida, volta e ida executadas, com contagem conferida.
- [ ] Nenhuma remoção na mesma entrega que a troca.
- [ ] Tempo de trava estimado para o volume de produção.
- [ ] Dado pessoal com prazo de retenção.
