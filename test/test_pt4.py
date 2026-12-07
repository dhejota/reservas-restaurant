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


def pedir(r, pessoas, nome="Cliente", turno=Turno.JANTAR):
    return r.criar_reserva(nome, "x", DATA, turno, pessoas)


def test_sem_mesa_entra_na_fila_em_ordem_de_chegada():
    r = restaurante_com(4)
    pedir(r, 4, "Ocupante")
    a, b = pedir(r, 4, "A"), pedir(r, 4, "B")
    assert r.fila(DATA, Turno.JANTAR) == [a, b]
    assert a.status is StatusReserva.EM_ESPERA and a.mesa is None


def test_cenario1_fifo_simples():
    r = restaurante_com(4)
    ocupante = pedir(r, 4, "Ocupante")
    a, b = pedir(r, 4, "A"), pedir(r, 4, "B")
    r.cancelar(ocupante)
    assert a.status is StatusReserva.CONFIRMADA
    assert b.status is StatusReserva.EM_ESPERA


def test_cenario2_grupo_grande_nao_bloqueia_mesa_pequena():
    r = restaurante_com(2)
    ocupante = pedir(r, 2, "Ocupante")
    a, b = pedir(r, 6, "A"), pedir(r, 2, "B")
    r.concluir(ocupante)
    assert b.status is StatusReserva.CONFIRMADA
    assert a.status is StatusReserva.EM_ESPERA
    assert r.fila(DATA, Turno.JANTAR)[0] is a  # mantém a primeira posição


def test_cenario3_almoco_nao_promove_fila_do_jantar():
    r = restaurante_com(4)
    almoco = pedir(r, 4, turno=Turno.ALMOCO)
    pedir(r, 4, turno=Turno.JANTAR)
    espera = pedir(r, 4, "Espera", turno=Turno.JANTAR)
    r.cancelar(almoco)
    assert espera.status is StatusReserva.EM_ESPERA


def test_cenario4_fila_vazia_so_devolve_a_mesa():
    r = restaurante_com(4)
    reserva = pedir(r, 4)
    r.concluir(reserva)
    assert len(r.consultar_disponiveis(DATA, Turno.JANTAR)) == 1
    assert r.fila(DATA, Turno.JANTAR) == []


def test_promovida_vincula_a_mesa_liberada_e_sai_da_fila():
    r = restaurante_com(4)
    ocupante = pedir(r, 4)
    mesa = ocupante.mesa
    espera = pedir(r, 3, "Espera")
    r.cancelar(ocupante)
    assert espera.mesa is mesa
    assert r.fila(DATA, Turno.JANTAR) == []


def test_cancelar_reserva_em_espera_nao_promove_ninguem():
    r = restaurante_com(4)
    pedir(r, 4)
    a, b = pedir(r, 4, "A"), pedir(r, 4, "B")
    r.cancelar(a)
    assert b.status is StatusReserva.EM_ESPERA


def test_regra_de_desperdicio_tambem_vale_na_fila():
    r = restaurante_com(8, politica=BestFit(tolerancia_sobra=2))
    ocupante = pedir(r, 8)
    sozinho, grupo = pedir(r, 1, "Sozinho"), pedir(r, 7, "Grupo")
    r.cancelar(ocupante)
    assert grupo.status is StatusReserva.CONFIRMADA
    assert sozinho.status is StatusReserva.EM_ESPERA