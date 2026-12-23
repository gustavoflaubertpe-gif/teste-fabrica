# Padrão de tela web

Leia antes `comum.md`. Vale junto com o arquivo da linguagem do servidor. Conferido em 22/12/2026.

## Escolha

Comece pela primeira linha que atende.

| Situação | Escolha | Por quê |
| --- | --- | --- |
| Site de conteúdo, poucos formulários | HTML gerado no servidor ou site estático (Astro) | Rápido, barato e bom para busca |
| Cadastro e painel interno, uma equipe | Tela do próprio framework: Blade ou Livewire, Django, Razor, Thymeleaf, com htmx se precisar | Um projeto só, sem API para manter |
| Equipe só de C# | Blazor | Mantém uma linguagem |
| Tela rica: editor, mapa, arrastar, muito estado | React 19, ou Vue 3 | Mais biblioteca e mais gente no mercado |
| Tela rica que também precisa de busca e carga rápida | Next.js (React) ou Nuxt (Vue) | Renderiza no servidor |
| Muitas equipes na mesma tela corporativa | Angular 22 | Estrutura única imposta |

React e Vue atendem os mesmos casos. Escolha o que a equipe conhece. Sem experiência, React tem mais material e vagas; Vue é mais simples de começar.

Cores, letras e componentes vêm do `docs/design/sistema.md`, definido pela skill `design`.

## Regras

- TypeScript em `strict`. Projeto novo em React ou Vue: Vite.
- Dado do servidor fica em biblioteca de busca com cache (TanStack Query) ou no próprio framework. Não copie para um estado global.
- Estado global só para o que é mesmo global: usuário, tema.
- `useEffect` é para sincronizar com algo externo. Valor calculado se calcula na renderização.
- Lista com chave estável, nunca o índice.
- Filtro, página e aba ficam na URL.
- Formulário valida na tela para ajudar e no servidor para valer.
- Token de sessão em cookie `HttpOnly`, `Secure` e `SameSite`. Não em `localStorage`.
- HTML vindo do usuário nunca entra por `dangerouslySetInnerHTML`, `v-html`, `MarkupString` ou equivalente sem limpeza.
- Tudo que está no navegador é público, inclusive variável de ambiente embutida no pacote.

## Blazor

- Comece com renderização estática e ligue a interatividade só no componente que precisa.
- Interactive Server exige conexão estável; WebAssembly tem carga inicial maior.
- Em Interactive Server, use `IDbContextFactory` por operação.
- `[Authorize]` na página não protege o dado. Confira no servidor.

## Medidas

| Medida | Alvo |
| --- | --- |
| Maior conteúdo visível (LCP) | até 2,5 s |
| Resposta à interação (INP) | até 200 ms |
| Deslocamento de layout (CLS) | até 0,1 |
| Acessibilidade | WCAG 2.2, nível AA |

## Testes

Lógica de tela com Testing Library, bUnit ou equivalente, buscando pelo rótulo que a pessoa vê. Playwright para os poucos fluxos que não podem quebrar, com verificação de acessibilidade pelo axe.
