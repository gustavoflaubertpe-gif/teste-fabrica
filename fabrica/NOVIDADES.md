# Novidades do pacote

A versão usa três números. O primeiro muda quando a esteira ou o verificador passa a exigir algo novo; o segundo, quando entra skill, padrão ou comando; o terceiro, em correção.

## 5.1.0 - 2026-12-22

- A trava passa a perceber código alterado por script, inclusive em segundo plano ou com commit no mesmo comando. Ela aponta os arquivos, cobra o acerto e avisa o dono do que sobrar. Não desfaz nada sozinha.
- No Windows, a trava passa a acompanhar o PowerShell, que ficava de fora.
- Só o dono desliga a trava, no terminal dele. Mudança nos arquivos que a controlam é apontada na hora, e o PR ganha um aviso.
- **Ao atualizar:** rode o instalador de novo no produto. Ele troca a configuração antiga da trava pela nova e mantém os seus ajustes. Reinicie o Claude Code depois.

## 5.0.0 - 2026-12-22

- Trava no Claude Code: sem demanda aberta em `docs/specs/`, a IA não altera código. O dono desliga com `fabrica.py trava desligar`.
- Projeto pronto também em Python e TypeScript. O comando `novo` agora pede `--linguagem`.
- Skill `design`: fluxo, protótipo e sistema de design antes do código da tela. `interface` passou a só programar.
- Skill `desempenho`: meta com número, medição, causa e comprovação do ganho.
- Três demandas de teste novas: tela, migração de banco e incidente.
- Comando `contraste`, para conferir cores.
- **Ao atualizar:** a spec ganhou as etapas `design` e `desempenho`. Em demanda em andamento, acrescente as duas linhas na tabela Etapas, com `n/a` e o motivo se não valerem.

## 4.0.0 - 2026-12-22

- Fábrica para qualquer linguagem: padrões de TypeScript, Python, Java, Go, Rust, PHP e C#, mais web, celular e um comum a todas.
- Guia de escolha em `arquitetura`: qual linguagem para cada sistema e funcionalidade, e por quê.
- Segundo guia em 13 skills, aberto só quando preciso: domínios de negócio, tecnologias legadas, ferramentas de teste, sinais de falha por linguagem, hospedagem e outros.
- Banco de dados fica só na skill `dados`, que agora ajuda a escolher o banco e cobre MySQL, SQL Server, SQLite, MongoDB e Redis.
- Menos etapas fixas: documentação, operação e teste de invasão só entram quando a condição vale. A classe G continua exigindo documentação e operação.
- Dois cenários de avaliação: uma demanda em Python e uma escolha de linguagem.
- Saíram `postgres.md` e `blazor.md` (foram para `dados` e `web.md`) e `sgbd.md`, que virou pacote separado.

## 3.0.0 - 2026-12-22

- Padrões de código em `fabrica/padroes/`: C# e .NET, PostgreSQL, Blazor e construção de SGBD.
- Projeto de referência em .NET 10 e comando `novo`, que cria um produto a partir dele.
- Guia em cada skill, com exemplos bons e ruins, conferência e critérios de reprovação.
- Demandas de teste em `avaliacao/`, para medir qualquer IA.
- Atualização que preserva ajustes locais, e comando `versao`.
- Atalhos em `.agents/skills/`, para ferramentas que procuram skills nessa pasta.
- O CI usa o verificador do ramo principal, para o PR não conseguir afrouxar a própria conferência.

## 2.0.0 - 2026-12-22

- Cinco skills novas: `analise-negocio`, `produto`, `dados`, `operacao` e `documentacao`.
- Regras no `AGENTS.md`, para funcionar em várias IAs.
- Instalador e verificador de demandas.
