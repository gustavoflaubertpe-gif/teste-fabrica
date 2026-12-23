# Padrão TypeScript e Node.js

Leia antes `comum.md`. Conferido em 22/12/2026.

**Bom para:** telas web, API ligada a uma tela, tempo real, funções na nuvem, equipe que quer uma linguagem só na frente e atrás.
**Ruim para:** cálculo pesado, que trava o laço de eventos; numérico e aprendizado de máquina.

## Base

| Tema | Padrão | Por quê |
| --- | --- | --- |
| Execução | Node.js 26 LTS, segurança até abril de 2029 | Só versão LTS vai para produção |
| Linguagem | TypeScript em `strict`, com `noUncheckedIndexedAccess` | Sem isso, `undefined` passa despercebido |
| API pequena ou média | Fastify | Validação e log prontos, pouco código |
| API grande, com várias equipes | NestJS | Impõe estrutura e injeção de dependência |
| Validação | Zod | O tipo sai do próprio esquema |
| Lint e formato | Biome | Uma ferramenta para os dois |
| Testes | Vitest; Playwright para a tela | Rápido, e entende TypeScript |
| Projeto pronto | `fabrica.py novo --linguagem typescript`, no pacote | API com login, banco, migração, testes e CI |
| Banco | Drizzle ou Prisma; `pg` direto em consulta complexa | Confira a versão estável antes de adotar |

## Comandos

| Para | Comando |
| --- | --- |
| Criar API | `npm init -y`, depois `npm i fastify zod` e `npm i -D typescript vitest @biomejs/biome @types/node` |
| Instalar | `npm ci` |
| Tipos | `npx tsc --noEmit` |
| Lint | `npx biome ci .` (ligue `vcs.useIgnoreFile` em `biome.json`, ou ele confere `dist/`) |
| Testes | `npx vitest run` |
| Vulnerabilidades | `npm audit` |

O Node roda TypeScript direto, sem compilar, desde que o código use só tipos que podem ser apagados: ligue `erasableSyntaxOnly`, importe com `.ts` e evite `enum`. `tsc` fica só para conferir tipos.

## Regra e resultado

```ts
export type Resultado = { ok: true; pedido: Pedido } | { ok: false; codigo: "pedido.nao_pode_cancelar" };

export function cancelar(pedido: Pedido): Resultado {
  if (pedido.situacao !== "aberto") {
    return { ok: false, codigo: "pedido.nao_pode_cancelar" };
  }
  return { ok: true, pedido: { ...pedido, situacao: "cancelado" } };
}
```

A união obriga quem chama a tratar o erro. Situação é união de textos, não `string`.

## Cuidados

- `any` e `as` desligam a verificação. Use `unknown` e valide com Zod.
- `number` é ponto flutuante: dinheiro em centavos inteiros, ou tipo decimal vindo do banco como texto.
- Toda `Promise` é aguardada ou tratada. Promessa solta engole erro.
- Chamadas independentes com `Promise.all`. Chamada externa com `AbortSignal.timeout(ms)`.
- `===` sempre. `??` em vez de `||` quando zero ou vazio são válidos.
- Trabalho pesado vai para worker ou outro serviço.
- Nunca una objeto recebido a objeto interno sem validar, por causa de poluição de protótipo.
- Pacote novo: veja manutenção e scripts de instalação. O npm é alvo comum de pacote falso.
