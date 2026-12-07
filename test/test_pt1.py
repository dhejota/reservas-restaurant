import pytest

from enums import StatusReserva, Turno
from mesa import Mesa
from reserva import Reserva

DATA = "2026-12-10"


def nova_reserva(pessoas=2):
    return Reserva("Ana", "ana@email.com", DATA, Turno.JANTAR, pessoas)


# --- Mesa ---------------------------------------------------------------
@pytest.mark.parametrize("capacidade", [0, -1, -10])
def test_mesa_nao_aceita_capacidade_menor_ou_igual_a_zero(capacidade):
    with pytest.raises(ValueError):
        Mesa(1, capacidade)


def test_mesa_nasce_ativa_e_pode_ser_desativada():
    mesa = Mesa(1, 4)
    assert mesa.ativa
    mesa.desativar()
    assert not mesa.ativa


# --- Reserva ------------------------------------------------------------
@pytest.mark.parametrize("pessoas", [0, -1])
def test_reserva_nao_aceita_zero_ou_negativo_de_pessoas(pessoas):
    with pytest.raises(ValueError):
        nova_reserva(pessoas)


def test_reserva_nasce_em_espera_sem_mesa():
    reserva = nova_reserva()
    assert reserva.status is StatusReserva.EM_ESPERA
    assert reserva.mesa is None


def test_confirmar_vincula_a_mesa():
    mesa = Mesa(7, 4)
    reserva = nova_reserva(3)
    reserva.confirmar(mesa)
    assert reserva.status is StatusReserva.CONFIRMADA
    assert reserva.mesa is mesa


def test_mesa_que_nao_comporta_o_grupo_e_recusada():
    reserva = nova_reserva(5)
    with pytest.raises(ValueError):
        reserva.confirmar(Mesa(1, 4))


def test_cancelada_nao_pode_virar_concluida():
    reserva = nova_reserva()
    reserva.confirmar(Mesa(1, 2))
    reserva.cancelar()
    with pytest.raises(ValueError):
        reserva.concluir()


def test_concluida_nao_pode_ser_cancelada():
    reserva = nova_reserva()
    reserva.confirmar(Mesa(1, 2))
    reserva.concluir()
    with pytest.raises(ValueError):
        reserva.cancelar()


def test_em_espera_nao_pode_ser_concluida_mas_pode_ser_cancelada():
    reserva = nova_reserva()
    with pytest.raises(ValueError):
        reserva.concluir()
    reserva.cancelar()
    assert reserva.status is StatusReserva.CANCELADA