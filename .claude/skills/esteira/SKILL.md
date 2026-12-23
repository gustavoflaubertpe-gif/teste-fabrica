---
name: esteira
description: Fluxo da fábrica de software para conduzir uma demanda do pedido à entrega. Use no início de toda funcionalidade, correção, refatoração, migração ou ajuste no produto, antes de escrever código.
---

# Esteira

Você conduz a demanda, abrindo só as skills de que ela precisa, na hora certa, e cumprindo o portão de cada etapa antes de avançar.

Abra `references/guia.md`, nesta pasta, antes de começar. Ele traz exemplos de entrega boa e ruim e a lista de conferência.

## 0. Primeiro uso no repositório

Se a seção Produto do `AGENTS.md` tiver campo `[preencher]`, descubra os valores no repositório (arquivos de build, CI, README) e preencha. Em Padrões, cite os arquivos de `fabrica/padroes/` que valem: `comum.md` sempre, o da linguagem encontrada, `web.md` se houver tela web e `movel.md` se houver aplicativo. Pasta vazia ou produto sem linguagem definida: a escolha é da skill `arquitetura`, com aceite do dono. Rode os comandos de build, lint e testes para confirmar que funcionam. Se o lint do produto ler a pasta `fabrica/`, exclua essa pasta da configuração dele, já com a demanda aberta. Pergunte ao dono, de uma vez só, o que não der para descobrir. Campo que não existe no produto recebe "não há", com o motivo.

Pedido de uma especialidade só, como revisar segurança, escolher tecnologia ou sugerir melhorias, abre direto a skill dela, sem spec. Se dele sair uma mudança no produto, a mudança entra pela esteira.

## 1. Triagem

Classifique a demanda e diga a classe na primeira mensagem, com o motivo em uma frase.

| Classe | Quando |
| --- | --- |
| P | Correção ou ajuste local, sem mudar contrato, banco ou segurança |
| M | Funcionalidade nova dentro da arquitetura atual |
| G | Muda arquitetura, contrato já usado por alguém, modelo de dados ou autenticação, ou envolve migração |

Padrão citado na seção Produto pode mudar a classe. Na dúvida entre duas classes, use a maior. Tocou em autenticação, dinheiro ou dado pessoal, nunca é P. Se a demanda crescer no caminho, reclassifique e faça as etapas que faltaram.

Copie `fabrica/modelos/spec.md` para `docs/specs/NNN-titulo-curto.md`, com o próximo número livre. Esse arquivo acompanha a demanda até o fim.

A demanda está aberta quando a spec tem classe, problema e critérios de aceite preenchidos e alguma etapa pendente. No Claude Code, a trava recusa alterar código fora disso. Os critérios saem da `analise-negocio`, não de um texto qualquer para passar. Precisou mexer no código depois de fechar tudo? Volte para `pendente` as etapas que serão refeitas.

## 2. Etapas e portões

Siga nesta ordem. "Se" quer dizer: faça quando a condição valer; senão, registre `n/a` com o motivo.

| Etapa | Skill | P | M | G | Portão |
| --- | --- | --- | --- | --- | --- |
| negocio | `analise-negocio` | mínima | sim | sim | Critérios de aceite testáveis e nenhuma pergunta aberta que mude o resultado |
| legado | `legado` | se | se | se | Comportamento atual descrito, com arquivo e linha, e fixado em testes |
| design | `design` | se | se | se | Fluxo e protótipo aceitos pelo dono, contraste medido |
| arquitetura | `arquitetura` | não | sim | sim | Contrato e solução na spec; na G, ADR aceito pelo dono |
| dados | `dados` | se | se | se | Migração de ida e volta testada em cópia ou banco de teste |
| construcao | `backend`, `interface` | sim | sim | sim | Build passando, nenhum erro novo de lint, testes do que foi escrito |
| qa | `qa` | sim | sim | sim | Cada critério de aceite ligado a um teste que passou |
| desempenho | `desempenho` | se | se | se | Meta com número atingida, com medição que dá para repetir |
| auditoria | `auditoria` | não | sim | sim | Nenhum bloqueio em aberto; dívida registrada |
| seguranca | `seguranca` | não | sim | sim | Nenhum achado crítico ou alto em aberto |
| invasao | `teste-invasao` | se | se | se | Fragilidades corrigidas, ou aceitas por escrito pelo dono |
| documentacao | `documentacao` | se | se | sim | Documentos afetados batem com o que foi entregue |
| operacao | `operacao` | se | se | sim | Plano de publicação e de reversão escrito |

Condições:

- `legado`: a mudança altera código sem teste e sem spec que descrevam o comportamento atual.
- `design`: tela nova, ou mudança de fluxo ou de aparência. Ajuste que segue o que já existe, não.
- `dados`: muda esquema, migra dados ou cria consulta sobre tabela grande.
- `desempenho`: a spec tem meta de tempo ou volume, a demanda nasceu de lentidão, ou a operação percorre muitos registros.
- `invasao`: o sistema ou a rota vai ficar exposto à internet pela primeira vez, ou a mudança mexe em login, permissão ou pagamento.
- `documentacao` em P e M: muda algo que o usuário ou outro sistema percebe.
- `documentacao` em G, sem documento afetado: registre `ok` e diga quais conferiu.
- `operacao` em P e M: a publicação exige passo além do normal, como migração, configuração, segredo ou serviço novo.

Ao cumprir cada portão, preencha a linha da etapa na spec com o resultado e a evidência: comando rodado e resultado, arquivo ou link.

Falha de lint ou de teste que já existia antes da demanda não reprova a etapa: confira que ela aparece também na versão anterior, registre na evidência e leve ao dono como sugestão. Se o teste que já falhava cobre o trecho alterado, trate dentro da demanda.

Se o aceite do `design` for a única coisa que falta, mostre o protótipo, faça o que não depende dele e deixe a etapa `pendente`.

`backend` e `interface` só avançam em paralelo depois que o contrato entre eles estiver na spec.

## 3. Revisão independente

`qa`, `auditoria`, `seguranca` e `teste-invasao` avaliam o código como se outra pessoa o tivesse escrito.

- No Claude Code, delegue `auditoria` e `seguranca` ao agente `revisor`, que só lê. Passe a ele a spec, a lista de arquivos alterados e as saídas de lint, cobertura e auditoria de dependências.
- Em outra ferramenta, use um agente ou uma sessão nova, se houver. Se não houver, releia a partir da spec e registre "revisão feita por quem construiu".

## 4. Reprovação

1. Volte à construção com o achado e corrija.
2. Refaça sempre o `qa` com a suíte inteira e a etapa que reprovou.
3. Se a correção mexeu em código que outra etapa já tinha aprovado, essa etapa revê o trecho alterado.
4. Se a correção mudou critério, contrato ou esquema, volte à etapa dona daquilo e refaça as seguintes.
5. Depois de duas reprovações pelo mesmo motivo, pare e consulte o dono.

## Não abra o PR quando

- Etapa obrigatória não tem evidência que outra pessoa consiga conferir.
- Critério de aceite está sem teste ou sem resultado.
- Há pergunta ao dono que muda o resultado e segue sem resposta.
- O código mudou depois da última verificação e ninguém refez a etapa.
- A mudança inclui algo que a spec não pede.

## 5. PR

Rode `python fabrica/fabrica.py demanda docs/specs/NNN-titulo-curto.md` e resolva o que ele apontar. Sem Python, confira a tabela de etapas à mão e diga que fez assim.

Abra o PR em rascunho com: o que mudou e por quê, link da spec, classe, resumo de build, lint e testes, riscos, como reverter e a dívida assumida. Sem acesso ao serviço de git, entregue esse texto ao dono.

## 6. Fechamento

- Publicação: skill `operacao`, com autorização do dono.
- Próximos passos: skill `produto`, até três sugestões.
- Aprendizado: decisão ou armadilha que sirva para a próxima demanda vai para a seção Produto do `AGENTS.md`. Se o mesmo erro aparecer pela segunda vez, proponha ao dono o ajuste na skill responsável.
