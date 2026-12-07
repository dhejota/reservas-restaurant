import pytest

from enums import StatusReserva, Turno
from mesa import Mesa
from restaurante import Restaurante

DATA = "2026-12-10"


@pytest.fixture
def r():
    rest = Restaurante()
    for numero, capacidade in [(1, 2), (2, 4), (3, 6)]:
        rest.cadastrar_mesa(Mesa(numero, capacidade))
    return rest


def numeros(mesas):
    return [m.numero for m in mesas]


def test_nao_permite_numero_de_mesa_duplicado(r):
    with pytest.raises(ValueError):
        r.cadastrar_mesa(Mesa(1, 10))


def test_filtra_por_quantidade_minima(r):
    assert numeros(r.consultar_disponiveis(DATA, Turno.JANTAR, 5)) == [3]


def test_mesa_reservada_some_so_naquele_turno(r):
    r.criar_reserva("A", "x", DATA, Turno.JANTAR, 2)  # mesa 1
    assert 1 not in numeros(r.consultar_disponiveis(DATA, Turno.JANTAR))
    assert 1 in numeros(r.consultar_disponiveis(DATA, Turno.ALMOCO))
    assert 1 in numeros(r.consultar_disponiveis("2026-12-11", Turno.JANTAR))


def test_nao_permite_duas_confirmadas_na_mesma_mesa_data_e_turno():
    rest = Restaurante()
    rest.cadastrar_mesa(Mesa(1, 4))
    rest.criar_reserva("A", "x", DATA, Turno.JANTAR, 4)
    segunda = rest.criar_reserva("B", "x", DATA, Turno.JANTAR, 4)
    assert segunda.status is StatusReserva.EM_ESPERA


def test_mesma_mesa_almoco_e_jantar_no_mesmo_dia():
    rest = Restaurante()
    rest.cadastrar_mesa(Mesa(1, 4))
    almoco = rest.criar_reserva("A", "x", DATA, Turno.ALMOCO, 4)
    jantar = rest.criar_reserva("B", "x", DATA, Turno.JANTAR, 4)
    assert almoco.mesa is jantar.mesa


def test_mesa_inativa_nao_aparece():
    rest = Restaurante()
    mesa = Mesa(1, 4)
    rest.cadastrar_mesa(mesa)
    mesa.desativar()
    assert rest.consultar_disponiveis(DATA, Turno.JANTAR) == []


@pytest.mark.parametrize("acao", ["cancelar", "concluir"])
def test_cancelar_ou_concluir_libera_a_mesa_na_hora(r, acao):
    reserva = r.criar_reserva("A", "x", DATA, Turno.JANTAR, 2)  # mesa 1
    assert 1 not in numeros(r.consultar_disponiveis(DATA, Turno.JANTAR))
    getattr(r, acao)(reserva)
    assert 1 in numeros(r.consultar_disponiveis(DATA, Turno.JANTAR))