# Guia de interface

## Estados da tela

| Estado | Ruim | Bom |
| --- | --- | --- |
| Carregando | Tela em branco | Indicação no lugar do conteúdo |
| Vazio | "Nenhum registro" | "Você ainda não tem pedidos." e o botão para criar |
| Erro | "Erro 500" | "Não foi possível carregar os pedidos. Tente de novo." e o botão |
| Sucesso | Nada acontece | O resultado aparece e o foco vai para ele |

## Formulário

- Rótulo sempre visível. Texto dentro do campo não substitui o rótulo.
- Erro ao lado do campo, dizendo como corrigir: "Informe um CEP com 8 números".
- O que a pessoa digitou continua lá depois do erro.
- Envio bloqueado enquanto processa.
- Botão que se repete em uma lista diz de quem é para o leitor de tela: `aria-label="Cancelar o horário de Ana Souza"`.
- Ação que apaga diz o que será apagado e, se possível, permite desfazer.

## Campo ruim e bom

Ruim, porque o leitor de tela não sabe o que é e o teclado não alcança o botão:

```html
<input placeholder="E-mail">
<div onclick="enviar()">Enviar</div>
```

Bom:

```html
<label for="email">E-mail</label>
<input id="email" type="email" autocomplete="email" required aria-describedby="email-erro">
<p id="email-erro" role="alert"></p>
<button type="submit">Enviar</button>
```

## Como conferir de verdade

Abra a tela no navegador. Ler o código não basta.

1. Faça a tarefa principal só com o teclado.
2. Reduza para 360 pixels de largura. Amplie o texto para 200%.
3. Force lista vazia, erro do servidor, texto muito longo e resposta lenta.
4. Rode uma verificação automática de acessibilidade, se o produto tiver.

Não conseguiu abrir? Diga isso na saída.

## Conferência

- [ ] Quatro estados cobertos, com teste nos que têm lógica.
- [ ] Teclado, foco visível, rótulo e contraste.
- [ ] Celular sem rolagem lateral.
- [ ] Componente existente reaproveitado.
- [ ] Nenhuma regra de negócio nova na tela.
