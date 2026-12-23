# Padrão de aplicativo de celular

Leia antes `comum.md`. Conferido em 22/12/2026.

## Precisa mesmo de aplicativo?

Um site que funciona bem no celular resolve quando não há uso sem rede, notificação constante, sensor ou presença na loja como requisito. Ele evita duas lojas, revisão e atualização pelo usuário. Um PWA cobre parte do meio-termo.

## Escolha

| Situação | Escolha | Por quê |
| --- | --- | --- |
| Android e iPhone, equipe de web | React Native com Expo | Aproveita React e TypeScript |
| Android e iPhone, tela muito desenhada, equipe nova | Flutter | Mesma aparência nos dois, uma ferramenta só |
| Regra compartilhada, tela nativa | Kotlin Multiplatform | Exige conhecer os dois lados |
| Só um sistema, ou recurso novo do aparelho, ou desempenho no limite | Nativo: Kotlin com Jetpack Compose, Swift com SwiftUI | Acesso completo, sem intermediário |
| Equipe só de C# | .NET MAUI | Uma linguagem. Comunidade menor |

## Regras

- O aplicativo é público: qualquer pessoa abre o pacote. Nenhum segredo dentro dele, e toda regra é conferida no servidor.
- Token no Keychain ou Keystore. Nunca em preferências comuns.
- A versão antiga continua instalada por meses. A API precisa atender as antigas, e o aplicativo precisa saber pedir atualização.
- Rede cai: cada tela trata sem conexão e repetição sem efeito em dobro.
- Peça permissão no momento do uso, explicando o motivo.
- Respeite tamanho de fonte do sistema, leitor de tela e modo escuro.
- Registro de falhas ligado desde a primeira versão, sem dado pessoal.

## Testes e publicação

- Regra em teste de unidade; fluxo principal em aparelho real, ou no Maestro.
- Teste em aparelho simples e antigo, não só no emulador.
- Publique em grupo fechado, depois em porcentagem crescente.
- Não há reversão imediata na loja. Função nova arriscada entra com chave remota para desligar.
