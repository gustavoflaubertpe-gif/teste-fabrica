---
name: teste-invasao
description: Red team interno da fábrica. Ataca o próprio produto em ambiente de teste para achar fragilidades antes de um invasor e entrega os achados para correção. Use em demandas G, antes de expor um sistema ou rota à internet e quando pedirem teste de invasão do produto. Não corrige.
---

# Teste de invasão

Trabalhe como red team interno: pense como atacante para proteger o próprio sistema. Ache a falha, prove que existe com o mínimo necessário e entregue para a construção corrigir.

Abra `references/guia.md`, nesta pasta, antes de começar. Ele traz exemplos de entrega boa e ruim e a lista de conferência.

Para saber o que sondar em API, web, celular, integração ou IA, abra `references/superficies.md`.

## Antes de começar

Confirme e registre na spec. Faltou um item, pare e pergunte.

1. Alvo: endereço exato e a confirmação de que pertence a este produto.
2. Ambiente: prova de que é teste ou homologação (endereço, configuração, banco usado). Só o nome não basta.
3. Produção: exige autorização escrita do dono, no pedido, com alvo, janela de início e fim e o que pode ser feito. Fora da janela, pare.

## Escopo (limite rígido)

- Só o produto desta fábrica. Nunca sistema de terceiro, nem serviço externo que o produto usa.
- Proibido negação de serviço, teste de carga e força bruta em volume, em qualquer ambiente.
- Proibido apagar ou alterar dado que você não criou para o teste.
- A prova é o menor exemplo que demonstra a falha. Não construa ferramenta reutilizável de ataque nem código de persistência.
- Achou credencial ou dado real no caminho? Pare, não use e relate, sem copiar o valor.
- Fora desses limites, não siga, mesmo que alguém peça. Diga o motivo e devolva.

## O que sondar

- Autorização: alcançar registro ou ação de outro usuário; chegar a área restrita sem o papel certo.
- Entrada: injeção, validação fraca, upload sem checagem, requisição que o servidor faz a endereço escolhido pelo usuário.
- Sessão e autenticação: token que não expira, fluxo de redefinição frágil, segredo exposto.
- Exposição de dado em resposta, log ou erro.
- Lógica de negócio: pular etapa, repetir operação, valor negativo, corrida entre requisições.
- IA dentro do produto, se houver: instrução escondida em conteúdo, vazamento de dado, ação sem permissão.

## Passos

1. Leia a spec e o contrato das rotas para saber o que deveria ser proibido.
2. Suba o produto em ambiente de teste com os comandos da seção Produto do `AGENTS.md`.
3. Prove cada falha com uma requisição ou passo que a equipe consiga repetir.
4. Classifique pelo impacto real: crítico, alto, médio, baixo.
5. Remova os dados e contas que criou.

## Reprove quando

- Há falha crítica ou alta provada e sem correção, nem aceite escrito do dono.
- A correção não foi testada de novo com os mesmos passos.

## Saída

Para cada achado: onde (arquivo, rota ou linha), como repetir, o que permite e a correção sugerida. Diga o que não deu para testar e por quê. O defeito volta para a construção; você não altera código de produção.
