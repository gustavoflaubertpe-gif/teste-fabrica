# Guia de legado

## Por onde começar

1. Rode o sistema, se possível, antes de ler tudo.
2. Siga um caso real da entrada até a gravação.
3. Procure o que o código não mostra: tarefa agendada, gatilho e procedure no banco, planilha que lê a tabela, arquivo trocado por pasta, outro sistema que chama.
4. Leia o histórico do git nos trechos estranhos. O motivo costuma estar na mensagem do commit.

## Registro de regra

Ruim: "O frete tem umas regras especiais para o Norte."

Bom:

| Regra | Onde | Certeza |
| --- | --- | --- |
| Peso igual a 10 kg já paga a faixa de cima (`>=`) | `frete.php:31` | Lida e confirmada em teste |
| CEP iniciado em 69 soma R$ 12 | `frete.php:44` | Lida. Motivo desconhecido, perguntar |
| Ninguém mais usa `FreteAntigo` | busca no repositório | Suposição: pode haver chamada de fora |

## Teste de caracterização

Fixa o que o sistema faz, não o que deveria fazer.

1. Escolha entradas que passem por cada desvio, e os limites de cada um.
2. Rode o código atual e copie a saída obtida para o teste.
3. Comportamento que parece erro entra no teste do mesmo jeito, com o comentário "comportamento atual, confirmar com o dono".
4. Só então mude o código. Se um teste falhar, foi você que mudou o comportamento.

```python
@pytest.mark.parametrize(("uf", "peso", "esperado"), [
    ("SP", "9.99", "20.00"),
    ("SP", "10.00", "35.00"),  # 10 kg já é a faixa de cima: comportamento atual, confirmar com o dono
])
def test_frete_atual(uf, peso, esperado): ...
```

## Fatia de migração

Boa fatia vai para produção sozinha, volta sozinha e pode ser comparada com o sistema antigo. Rode os dois lados com as mesmas entradas e registre cada diferença como erro, melhoria aceita pelo dono ou dúvida.

## Conferência

- [ ] Quem chama e quem lê os dados está mapeado.
- [ ] Cada regra com arquivo e linha.
- [ ] Limites de cada desvio cobertos por teste antes da mudança.
- [ ] Nenhuma "correção" de comportamento estranho sem o dono.
