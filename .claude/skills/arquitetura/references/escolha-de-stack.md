# Escolher linguagem e plataforma

Só há escolha em produto novo, ou em parte nova que o sistema atual não atende. Em produto que já existe, continue na linguagem dele. Trocar exige ADR com o problema que a linguagem atual não resolve.

Não existe linguagem melhor em tudo. Existe a que atende o requisito com menor custo para quem vai manter.

## Como decidir

Pergunte nesta ordem e pare quando sobrar uma opção.

1. **O lugar obriga?** iPhone nativo pede Swift; navegador, JavaScript ou WebAssembly; WordPress, PHP; Unity, C#.
2. **Existe biblioteca que só há em uma?** Aprendizado de máquina está em Python.
3. **Quem vai manter?** A linguagem que a pessoa ou a equipe conhece vence empate, e costuma vencer diferença pequena.
4. **Que requisito medido aperta?** Latência, memória, tempo de partida, volume. Sem número, não é requisito.
5. **Onde vai rodar e quanto pode custar?**
6. **Dá para contratar e achar ajuda?**

Quem mantém é uma pessoa com ajuda de IA? Prefira linguagem com tipos, muito uso e ferramentas que apontem erro sozinhas. O compilador revisa o que a IA escreve.

## Por tipo de sistema

| Sistema | Primeira opção | Por quê | Também serve |
| --- | --- | --- | --- |
| Site institucional, blog | Astro, ou WordPress se o dono vai editar | Rápido e barato | Qualquer gerador estático |
| Loja virtual comum | Plataforma pronta | Pagamento, frete e fiscal já resolvidos | WooCommerce; próprio só com regra única |
| Cadastro, gestão, painel interno | Django, Laravel ou ASP.NET Core | Login, formulário, migração e administração prontos | Spring Boot, Rails |
| Produto web com tela rica | TypeScript, com React e Next.js | Uma linguagem na frente e atrás | Vue com Nuxt; API em outra linguagem |
| API corporativa, muitas integrações | Java com Spring Boot, ou C# com ASP.NET Core | Maturidade, tipos, suporte longo | Go |
| Banco, seguro, contabilidade | Java ou C# | Decimal nativo, transação e auditoria maduras | |
| Serviço com muitas conexões | Go | Concorrência simples e pouco consumo | Java com threads virtuais, Elixir, Rust |
| Conversa, colaboração em tempo real | TypeScript com WebSocket, ou Elixir com Phoenix | Feitos para muitas conexões abertas | C# com SignalR, Go |
| Aprendizado de máquina, análise de dados | Python | As bibliotecas estão lá | R para estatística |
| Função com IA generativa | Python ou TypeScript | Kits oficiais dos fornecedores | Qualquer uma, por HTTP |
| Automação, robô, integração pequena | Python | Curto e cheio de bibliotecas | TypeScript, ou n8n sem código |
| Celular, dois sistemas | React Native ou Flutter | Um código para os dois | Ver `fabrica/padroes/movel.md` |
| Programa para Windows | C# com WPF ou WinUI | Integração com o sistema | Tauri, Electron |
| Programa para três sistemas | Tauri ou Electron | Tela web dentro do programa | Avalonia, Flutter |
| Linha de comando para distribuir | Go ou Rust | Executável único | Python, se o público já tem |
| Jogo | Unity (C#) ou Godot | Editor e lojas prontos | Unreal (C++) para visual pesado |
| Embarcado, driver | C, C++ ou Rust | Controle de memória, sem coletor | MicroPython para protótipo |
| Motor de banco, compilador, codec | Rust, C++ ou Go | Controle de memória e desempenho | C#, Java, aceitando o coletor |
| Protótipo para validar ideia | A que você domina | O objetivo é aprender rápido | |

## Por funcionalidade dentro de um sistema

A linguagem do sistema quase sempre basta. Só separe quando a coluna do meio for verdade.

| Funcionalidade | Separe se | Para onde |
| --- | --- | --- |
| Relatório e planilha | Trava as outras requisições | Tarefa em segundo plano, mesma linguagem |
| Envio de e-mail e notificação | Sempre fora da requisição | Fila ou tabela de pendências |
| Previsão, classificação, recomendação | Precisa de modelo treinado | Serviço em Python, com contrato pequeno |
| Processar imagem ou vídeo | Passa de poucos segundos | Trabalhador separado usando FFmpeg ou libvips |
| Busca em texto | A do banco não atende, medida | OpenSearch, Meilisearch |
| Tempo real | O framework não suporta | Serviço de conexões, ou serviço pronto |
| Cálculo pesado | Medido, e o algoritmo já foi melhorado | Go ou Rust |
| Pagamento, nota fiscal, login social | Sempre | Fornecedor. Não construa |

Cada linguagem a mais cobra outro CI, outra atualização, outro conhecimento. Duas é comum. Três precisa de motivo forte.

## Comparação

| | Tipos | Escrever rápido | Desempenho | Concorrência | Melhor em |
| --- | --- | --- | --- | --- | --- |
| Python | Opcionais | Muito alto | Baixo em código puro | Limitada, boa para espera | Dados e IA |
| TypeScript | Bons, só na compilação | Alto | Médio | Boa para espera | Web de ponta a ponta |
| PHP | Parciais | Alto | Médio | Um processo por requisição | Web com hospedagem simples |
| C# | Fortes | Alto | Alto | Muito boa | Gestão, API, Windows, jogos |
| Java | Fortes | Médio | Alto | Muito boa | Corporativo de longa vida |
| Go | Fortes e simples | Médio | Alto | Muito boa | Serviço de rede e infraestrutura |
| Rust | Muito fortes | Baixo no começo | Muito alto | Muito boa, conferida na compilação | Sistema de baixo nível |

A tabela é uma orientação geral. Se desempenho decide, meça o caso real.

## Resposta ao dono

Ruim: "Recomendo microsserviços em Go com Kubernetes, por ser moderno e escalável."

Bom: "Recomendo Django com PostgreSQL. É agenda e cadastro, e ele já traz login e painel. Você conhece Python, então consegue manter. Descartei React com API separada, porque seriam dois projetos para uma tela simples, e Laravel, que atenderia igual mas é novo para você. Reveja se precisar de aplicativo próprio na loja."

Sempre: a recomendação, o motivo ligado ao caso dele, duas alternativas reais e quando rever. Confirme versão e suporte na documentação oficial. Registre em ADR.

## Conferência

- [ ] Perguntei o que a pessoa conhece e quem vai manter.
- [ ] Considerei usar algo pronto em vez de construir.
- [ ] Todo requisito que decidiu a escolha tem número ou obrigação do lugar.
- [ ] A versão escolhida tem suporte.
- [ ] O padrão da linguagem existe em `fabrica/padroes/`, ou foi proposto.
