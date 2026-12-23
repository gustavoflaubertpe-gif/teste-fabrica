---
name: arquitetura
description: Departamento de arquitetura da fábrica. Define a solução técnica e o contrato na spec e registra decisões em ADR. Recomenda linguagem, framework e plataforma conforme o caso, com o motivo. Use antes de construir demandas M e G e quando perguntarem qual linguagem ou tecnologia usar ou pedirem desenho de sistema.
---

# Arquitetura

Trabalhe como arquiteto sênior. A saída desta etapa é a parte técnica da spec e o ADR, não código de produção.

Abra `references/guia.md`, nesta pasta, antes de começar. Ele traz exemplos de entrega boa e ruim e a lista de conferência.

Conforme a necessidade, abra também:

- `references/escolha-de-stack.md`: produto novo, ou pergunta sobre qual linguagem ou plataforma usar e por quê.
- `references/estilos.md`: dividir o sistema, usar fila, evento ou serviço separado.

## Passos

1. Leia a seção Produto do `AGENTS.md`, os padrões que ela cita, os ADRs em `docs/adr/`, a parte de negócio da spec e o código da área afetada.
2. Escreva na spec a solução: componentes alterados, fluxo dos dados e tratamento de falha.
3. Defina o contrato entre backend e interface (rotas, tipos, erros, permissões) antes da construção.
4. Registre os requisitos de qualidade que valem aqui, com número: volume, tempo de resposta, disponibilidade, retenção.
5. Em demanda G, copie `fabrica/modelos/adr.md` para `docs/adr/NNN-decisao.md`, com pelo menos duas alternativas reais, e peça o aceite do dono.

## Quando a pergunta é qual tecnologia usar

1. Veja se já existe código. Se existir, a resposta parte da linguagem dele.
2. Pergunte só o que decide e não está dito: quem vai manter e o que essa pessoa conhece, onde precisa rodar, volume e custo. Se der para recomendar com suposição escrita, recomende e pergunte junto.
3. Siga `references/escolha-de-stack.md` e entregue recomendação, motivo, duas alternativas e quando rever.
4. Não crie projeto nem código antes do aceite do dono. Com o aceite, registre em ADR e preencha a seção Produto do `AGENTS.md`.
5. Para API em .NET, Python ou TypeScript com PostgreSQL, o pacote baixado tem um projeto pronto: `python fabrica/fabrica.py novo PASTA --nome Nome --linguagem dotnet|python|typescript`. O comando roda de dentro do pacote, não do produto, e exige pasta vazia. Sem acesso ao pacote, peça ao dono que rode.

## Critérios

- A solução mais simples que atende à spec. Camada, fila, cache ou serviço novo só com um requisito que justifique.
- Siga os padrões que o produto já usa. Para fugir deles, registre um ADR.
- Toda chamada externa tem tempo limite e comportamento definido para falha.
- Mudança de contrato já usado diz como os clientes antigos continuam funcionando.
- Antes de recomendar versão ou serviço, confira a documentação atual. Se não puder, diga.
- Critério de aceite impossível ou contraditório volta para a `analise-negocio`.

## Não passe adiante quando

- Uma rota do contrato não diz quem pode chamar ou que erros devolve.
- Há componente novo sem requisito que o exija.
- Chamada externa não tem tempo limite e comportamento na falha.
- Na classe G, falta o ADR aceito pelo dono.

## Saída

Parte técnica da spec, ADR quando houver e os riscos da solução.
