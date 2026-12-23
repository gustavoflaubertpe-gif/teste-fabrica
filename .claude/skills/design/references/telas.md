# Telas

Para web, leia também `fabrica/padroes/web.md`; para celular, `fabrica/padroes/movel.md`. O `docs/design/sistema.md` do produto vence o que está aqui.

## Antes de desenhar

1. Qual a tarefa da pessoa nesta tela, em uma frase?
2. Qual a ação principal? Só uma tem destaque.
3. O que ela precisa ver para decidir? O resto fica um clique depois.
4. De onde ela veio e para onde vai?

## Hierarquia

- O que está relacionado fica perto. Espaço separa melhor que linha e caixa.
- Texto de leitura com até uns 75 caracteres por linha.
- Cor com significado fixo: ação, erro, aviso, sucesso. Nunca só a cor: acompanhe de texto ou ícone.

## Escolha do componente

| Necessidade | Use | Evite |
| --- | --- | --- |
| Escolher 1 entre até 5 | Opções visíveis | Lista suspensa |
| Escolher 1 entre muitas | Campo com busca | Lista suspensa com 200 itens |
| Ligar e valer na hora | Chave | Caixa com botão salvar |
| Data conhecida, como nascimento | Campo digitado | Calendário |
| Confirmar algo perigoso | Diálogo que diz o que será perdido | "Tem certeza?" |
| Avisar que deu certo | Mensagem na página | Diálogo que exige OK |
| Comparar registros | Tabela, com número à direita | Cartões |

Use o elemento nativo do HTML antes de criar um. Menu, aba e diálogo feitos à mão seguem o padrão ARIA do W3C.

## Texto da tela

- Botão diz a ação: "Cancelar pedido", não "Confirmar".
- Mensagem de erro: o que houve e o que fazer. Sem culpar.
- A mesma coisa tem o mesmo nome em todas as telas.
- Data, moeda e número no formato do Brasil, salvo se o produto tiver outro público.

## Marcas de tela genérica

Degradê roxo, tudo em cartão, ícone sem função, três colunas de vantagens, animação em tudo, texto vago como "Potencialize seus resultados". Retire o que não ajuda a tarefa.
