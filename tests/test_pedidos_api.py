from datetime import timedelta
from uuid import UUID, uuid4

import pytest
from conftest import ClienteDe
from fastapi import FastAPI
from fastapi.testclient import TestClient

from testefabrica.config import Config
from testefabrica.erros import AlteradoPorOutro
from testefabrica.pedidos.repositorio import RepositorioPedidos
from testefabrica.seguranca import criar_token

ITENS = [
    {"produto": "Caneta", "quantidade": 3, "preco_unitario": "2.50"},
    {"produto": "Caderno", "quantidade": 1, "preco_unitario": "10.00"},
]


def criar_pedido(http: TestClient) -> str:
    resposta = http.post("/pedidos", json={"itens": ITENS})
    assert resposta.status_code == 201
    endereco: str = resposta.headers["Location"]
    return endereco


def test_criar_e_consultar_devolve_o_total(cliente_de: ClienteDe) -> None:
    http = cliente_de("ana")

    pedido = http.get(criar_pedido(http)).json()

    assert (pedido["total"], pedido["situacao"]) == ("17.50", "aberto")


def test_sem_login_ou_com_token_vencido_responde_401(app: FastAPI, config: Config) -> None:
    vencido = criar_token("ana", config.jwt_segredo, timedelta(seconds=-1))

    for cabecalho in ({}, {"Authorization": f"Bearer {vencido}"}):
        resposta = TestClient(app).get(f"/pedidos/{uuid4()}", headers=cabecalho)
        assert resposta.status_code == 401
        assert resposta.headers["content-type"] == "application/problem+json"


def test_pedido_de_outro_cliente_responde_404(cliente_de: ClienteDe) -> None:
    endereco = criar_pedido(cliente_de("ana"))

    assert cliente_de("beto").get(endereco).status_code == 404
    assert cliente_de("beto").post(f"{endereco}/cancelamento").status_code == 404


@pytest.mark.parametrize(
    "itens",
    [
        [],
        [{"produto": "Caneta", "quantidade": 0, "preco_unitario": "1"}],
        [{"produto": "Caneta", "quantidade": 1, "preco_unitario": "-1"}],
    ],
)
def test_entrada_invalida_responde_400(cliente_de: ClienteDe, itens: list[object]) -> None:
    assert cliente_de("ana").post("/pedidos", json={"itens": itens}).status_code == 400


def test_cancelar_duas_vezes_responde_409(cliente_de: ClienteDe) -> None:
    http = cliente_de("ana")
    cancelamento = f"{criar_pedido(http)}/cancelamento"

    assert http.post(cancelamento).status_code == 204
    segunda = http.post(cancelamento)

    assert (segunda.status_code, segunda.json()["codigo"]) == (409, "pedido.nao_pode_cancelar")


def test_alteracoes_simultaneas_nao_se_sobrescrevem(app: FastAPI, cliente_de: ClienteDe) -> None:
    pedido_id = UUID(criar_pedido(cliente_de("ana")).split("/")[-1])
    with app.state.motor.connect() as um, app.state.motor.connect() as dois:
        lido_por_um = RepositorioPedidos(um).obter_do_cliente(pedido_id, "ana")
        lido_por_dois = RepositorioPedidos(dois).obter_do_cliente(pedido_id, "ana")
        assert lido_por_um and lido_por_dois
        RepositorioPedidos(um).atualizar_situacao(lido_por_um.cancelar())
        um.commit()

        with pytest.raises(AlteradoPorOutro):
            RepositorioPedidos(dois).atualizar_situacao(lido_por_dois.cancelar())


def test_saude_e_publica(app: FastAPI) -> None:
    assert TestClient(app).get("/saude").text == "ok"
