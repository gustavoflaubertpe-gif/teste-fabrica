# Padrão comum a qualquer linguagem

Vale sempre. O arquivo da linguagem acrescenta o que é próprio dela.

## Ordem de prioridade

1. O que o produto já usa.
2. O arquivo da linguagem em `fabrica/padroes/`.
3. O costume oficial da linguagem.

Linguagem sem arquivo aqui (Ruby, Elixir, C++, outra): siga este documento e o guia de estilo oficial dela. Se o produto for continuar nela, proponha criar o arquivo.

## Base de todo projeto

| Item | Regra |
| --- | --- |
| Versão | Uma com suporte ativo, fixada em arquivo do repositório |
| Dependências | Arquivo de trava versionado. Instalação do CI usa a trava |
| Formatador e lint | Um de cada, rodando no CI. Estilo não se discute em revisão |
| Tipos | Verificação estática no modo estrito, quando a linguagem tiver |
| Testes | Um comando roda todos |
| Vulnerabilidades | Auditoria de dependências no CI |
| Configuração | Por ambiente, validada na partida. Segredo fora do repositório |

## Estrutura

- Regra de negócio não conhece HTTP, tela nem banco. Ela recebe dados e devolve resultado.
- Organize por assunto (`pedidos/`), não por tipo (`controllers/`, `services/`).
- Abstração só para o que é externo ou já tem duas implementações.
- Comece com um sistema só, dividido em módulos. Separar serviço exige motivo.

## Código

- Nome diz o que é. No domínio, use as palavras do dono do negócio, no idioma dele.
- Dinheiro em decimal exato ou inteiro de centavos. Nunca ponto flutuante.
- Instante em UTC, com fuso no tipo. O relógio é passado de fora, para o teste poder fixar.
- Erro esperado de negócio tem tipo e código próprios. Erro inesperado sobe e vira log.
- Toda espera externa tem tempo limite. Repetição só no que pode ser repetido.
- Entrada externa é validada na borda e vira tipo interno.
- Log estruturado, com identificador da requisição. Sem senha, token nem dado pessoal.

## API HTTP

| Situação | Resposta |
| --- | --- |
| Criou | 201 com `Location` |
| Formato inválido | 400 |
| Sem login | 401 |
| Sem o papel exigido | 403 |
| Não existe, ou é de outro usuário | 404 |
| Conflito com o estado atual | 409 |
| Regra de negócio violada | 422 |

- Login exigido por padrão. Rota pública é declarada.
- A busca usa o identificador e o dono juntos.
- Erro no formato `application/problem+json` (RFC 9457), com código estável.
- Lista paginada, com limite máximo.

## Git

- Um ramo curto por demanda: `demanda/012-cancelar-pedido`.
- Conventional Commits: `feat`, `fix`, `refactor`, `test`, `docs`, `build`, `ci`.
- Refatoração e mudança de comportamento em commits separados.
