# Legado por tecnologia

Confirme versão e suporte na documentação oficial antes de recomendar destino.

| Origem | Onde a regra se esconde | Caminho comum |
| --- | --- | --- |
| VB6, Delphi, Access | Evento de botão, formulário, consulta gravada no Access | Regra primeiro para um serviço; tela depois. Delphi ainda tem versão atual: atualizar pode bastar |
| COBOL | Copybook, JCL, ordem dos lotes | Interface em volta; migrar lote por lote, comparando arquivos |
| .NET Framework, Web Forms, WCF | `Page_Load`, `ViewState`, `Global.asax`, `web.config` | .NET atual por partes, com proxy na frente |
| Java 8 ou anterior, EJB, Struts, JSP | XML de configuração, JSP com código, interceptador | Atualizar o Java de LTS em LTS; `javax` vira `jakarta`; OpenRewrite ajuda |
| PHP 5 ou 7 sem framework | `include` em cadeia, variável global, SQL na página | Testes por HTTP; subir de versão com Rector; mover rota a rota |
| WordPress muito alterado | `functions.php`, plugin modificado, atalho no conteúdo | Separar em plugin próprio, voltar o núcleo ao original |
| jQuery, AngularJS | Regra no evento da tela, HTML montado em texto | Trocar tela por tela, convivendo |
| Python 2 | Divisão inteira, texto e bytes | Testes primeiro, depois Python atual |
| Node antigo com callbacks | Erro ignorado no callback, versão presa | Subir de LTS em LTS, `async`, tipos aos poucos |
| Procedures no banco | Gatilho, tarefa agendada do banco, vista sobre vista | Testar a procedure pelo banco; tirar uma por vez, se houver motivo |
| Planilha que virou sistema | Fórmula, macro, cor da célula | A planilha é a spec. Compare resultados linha a linha |

## Estratégias

| Estratégia | Quando |
| --- | --- |
| Deixar como está, isolado | Funciona, muda pouco, sem risco de segurança |
| Atualizar a versão no lugar | A tecnologia ainda vive |
| Envolver com uma interface nova | Outros sistemas precisam dos dados |
| Trocar aos poucos, com roteamento na frente | Sistema importante que não pode parar. É a escolha padrão |
| Reescrever de uma vez | Sistema pequeno e bem entendido |

Reescrita total de sistema grande costuma atrasar e perder regra. Se o dono pedir, mostre o caminho em fatias antes.

## Convivência de dois sistemas

- Cada dado tem um dono só. O outro lê.
- Sessão, permissão e usuário precisam funcionar nos dois.
- Combine a data em que o antigo sai, ou os dois ficam para sempre.
- Codificação de texto (Latin-1, EBCDIC), casas decimais, data de dois dígitos e nulo representado por zero causam a maior parte das diferenças.
