# O que sondar em cada superfície

Os limites do `SKILL.md` valem para tudo aqui: só o próprio produto, em ambiente de teste, com prova mínima.

| Superfície | Sonde |
| --- | --- |
| API | Trocar identificador entre duas contas suas; método não previsto; campo a mais no corpo; versão antiga da rota; lista sem limite |
| Tela web | Texto com marcação em cada campo que aparece para outra pessoa; ação sem proteção contra requisição de outro site; redirecionamento para endereço externo |
| Login | Mensagem que revela se a conta existe; token que vale depois de sair; redefinição usada duas vezes; troca de senha sem a antiga |
| Celular | Segredo dentro do pacote; dado sensível gravado sem proteção; link interno que abre tela restrita; regra só no aplicativo |
| Arquivo enviado | Tipo trocado; nome com caminho; imagem com dimensão absurda; arquivo de outra pessoa pelo endereço |
| Integração e webhook | Assinatura ausente ou errada aceita; repetição da mesma mensagem; endereço interno informado pelo usuário |
| Fila e tarefa | Mensagem malformada; tarefa executada com permissão maior que a de quem pediu |
| Função com IA | Instrução escondida em documento; pedido para mostrar dado de outro usuário; ferramenta acionada sem permissão |
| Nuvem | Depósito de arquivos público; painel aberto; porta de banco acessível de fora |
| Regra de negócio | Valor negativo; pular etapa; usar benefício duas vezes ao mesmo tempo; mudar preço no caminho |

Limite de tentativa de login se confere pela configuração e com poucas requisições. Não faça força bruta.

## Ferramentas

`curl` ou o cliente HTTP do próprio teste resolvem quase tudo, e viram teste automático. OWASP ZAP em modo passivo ajuda na web. Varredura ativa só no ambiente local e com ritmo baixo, porque ela envia muita requisição.

Toda falha corrigida vira teste de integração, para não voltar.

## Referências

OWASP Web Security Testing Guide para web, OWASP API Security Top 10 para API, OWASP MASTG para celular e OWASP Top 10 para aplicações com LLM.
