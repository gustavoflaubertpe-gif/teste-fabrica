# Guia de backend

O jeito de cada linguagem está em `linguagens.md`, nesta pasta, e em `fabrica/padroes/`.

## Posse do registro

Ruim, porque qualquer usuário logado lê o pedido de outro:

```sql
select * from pedidos where id = $1
```

Bom, porque o dono faz parte da busca, em SQL ou no ORM:

```sql
select * from pedidos where id = $1 and cliente_id = $2
```

O dono vem da sessão ou do token, nunca do corpo da requisição.

## Regra no lugar certo

Ruim, porque a regra vive na rota e a próxima rota vai esquecê-la:

```python
if pedido.situacao == "enviado":
    return resposta(409)
pedido.situacao = "cancelado"
```

Bom, porque só existe um jeito de cancelar, e ele confere a regra:

```python
pedido.cancelar()  # recusa se não estiver aberto
```

## Operação repetida

Cobrança, webhook e mensagem chegam em dobro. Guarde o identificador da operação com restrição `unique`, na mesma transação do efeito. Se já existe, devolva o resultado anterior.

## Gravar e avisar

Gravar no banco e chamar um serviço externo não é uma transação só. Grave a intenção junto com o dado e deixe uma tarefa enviar, com repetição.

## Correção de bug

1. Escreva o teste que reproduz e veja falhar pelo motivo certo.
2. Corrija a causa, não o sintoma. Se o valor chegou errado, procure onde ficou errado.
3. Procure o mesmo erro em outros pontos. Relate o que estiver fora do escopo.

## Conferência

- [ ] Li o código vizinho e segui o jeito dele.
- [ ] Permissão e posse conferidas no servidor.
- [ ] Teste do sucesso, de cada recusa e de outro usuário.
- [ ] Nenhuma exceção engolida; toda espera externa tem limite.
- [ ] Nada de segredo ou dado pessoal no log.
- [ ] Diferença final relida: só o que a spec pede.
