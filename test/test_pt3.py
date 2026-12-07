import pytest

from enums import StatusReserva, Turno
from mesa import Mesa
from politicas import BestFit
from restaurante import Restaurante

DATA = "2026-12-10"


def restaurante_com(*capacidades, politica=None):
    r = Restaurante(politica)
    for numero, cap in enumerate(capacidades, start=1):
        r.cadastrar_mesa(Mesa(numero, cap))
    return r


def pedir(r, pessoas):
    return r.criar_reserva("Cliente", "x", DATA, Turno.JANTAR, pessoas)


@pytest.fixture
def r():
    return restaurante_com(2, 4, 6, 8)


def test_cenario1_tres_pessoas_na_mesa_de_4(r):
    assert pedir(r, 3).mesa.capacidade == 4


def test_cenario2_duas_pessoas_na_mesa_de_2(r):
    assert pedir(r, 2).mesa.capacidade == 2


def test_cenario3_com_2_e_4_ocupadas_vai_para_a_de_6(r):
    pedir(r, 2)  # mesa de 2
    pedir(r, 3)  # mesa de 4
    assert pedir(r, 2).mesa.capacidade == 6


def test_cenario4_dez_pessoas_nao_alocam_mesa_menor(r):
    assert pedir(r, 10).status is StatusReserva.EM_ESPERA


def test_empate_escolhe_menor_numero():
    rest = Restaurante()
    for numero in (9, 3, 5):  # cadastradas fora de ordem
        rest.cadastrar_mesa(Mesa(numero, 4))
    assert [pedir(rest, 4).mesa.numero for _ in range(3)] == [3, 5, 9]


def test_desperdicio_impede_uma_pessoa_em_mesa_de_8():
    rest = restaurante_com(8, politica=BestFit(tolerancia_sobra=2))
    assert pedir(rest, 1).status is StatusReserva.EM_ESPERA


def test_desperdicio_aceita_sobra_dentro_do_limite():
    rest = restaurante_com(8, politica=BestFit(tolerancia_sobra=2))
    assert pedir(rest, 6).mesa.capacidade == 8  # sobra 2