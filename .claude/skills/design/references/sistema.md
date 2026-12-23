# Sistema de design

O conjunto pequeno de decisões que deixa todas as telas com a mesma cara. Fica em `docs/design/sistema.md`, e os valores viram variáveis no código.

Comece com o mínimo: um produto novo precisa de 1 cor de marca, 5 tons neutros, 3 cores de significado, 1 família de letra e uns 6 componentes. Acrescente quando uma tela precisar.

## Cores

| Papel | Uso | Regra |
| --- | --- | --- |
| `fundo`, `superficie` | Página e cartões | Claros no tema claro, escuros no escuro |
| `texto`, `texto-suave` | Leitura e apoio | 4,5 sobre `fundo` e sobre `superficie` |
| `borda` | Separar | 3 sobre o fundo, se for a borda que mostra o campo |
| `acao`, `sobre-acao` | Botão principal e link; texto em cima dele | 4,5 entre os dois |
| `erro`, `aviso`, `sucesso` | Só com esse significado | 4,5, sempre com texto ou ícone |
| `foco` | Contorno do teclado | 3 sobre o fundo |

O nome diz o papel, não a cor: `acao`, não `azul`. Assim a marca muda sem renomear nada.

De onde vem a cor da marca: logotipo, fachada, material do dono. Se não há nada, proponha duas opções ligadas ao negócio e deixe ele escolher. Fuja do roxo em degradê, que virou marca de tela gerada.

Tema escuro só se o dono pedir ou o uso exigir, como ambiente com pouca luz. Ele dobra a conferência de contraste.

## Letra e espaço

- Letra do sistema (`system-ui`) carrega na hora e serve para quase todo sistema interno. Fonte própria: uma família, dois pesos, hospedada junto com o produto, com licença conferida.
- Tamanhos: 14, 16, 20, 25, 31. Texto comum em 16. Campo no celular nunca abaixo de 16, ou o iPhone amplia a tela.
- Altura de linha: 1,5 no texto, 1,2 no título.
- Espaços: 4, 8, 16, 24, 32, 48. Cantos: um valor, dois no máximo. Sombra só no que flutua.

## Variáveis no código

```css
:root {
  --cor-fundo: #ffffff;
  --cor-texto: #1f2933;
  --cor-acao: #0b5c4a;
  --cor-sobre-acao: #ffffff;
  --espaco-2: 0.5rem;
  --espaco-4: 1rem;
}
.botao-principal { background: var(--cor-acao); color: var(--cor-sobre-acao); padding: var(--espaco-2) var(--espaco-4); }
```

Cor escrita direto no componente é defeito: a próxima mudança de marca não a encontra.

## Componentes

Para cada um: quando usar, quando não usar, variações e estados (normal, foco, desligado, carregando, erro). Os primeiros costumam ser botão, campo, seleção, aviso, tabela ou lista e diálogo.

## Usar pronto ou criar

| Situação | Escolha |
| --- | --- |
| Sistema interno, prazo curto | Biblioteca pronta, com as cores do produto |
| Produto com marca própria em React | Componentes sem estilo e acessíveis (Radix, React Aria, Base UI), ou shadcn/ui, que copia o código para o produto |
| Tela feita no servidor | HTML nativo e CSS próprio, ou a biblioteca do framework |
| Produto que já tem biblioteca | Ela. Trocar exige ADR |

Confira manutenção e versão na documentação antes de adotar.

## Quando o dono manda uma referência

Extraia o que ela tem de bom (espaço, hierarquia, ritmo) e diga isso com palavras. Não copie marca, ilustração nem texto de outra empresa.
