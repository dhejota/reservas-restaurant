from enum import Enum


class Turno(Enum):
    ALMOCO = "ALMOCO"
    JANTAR = "JANTAR"


class TipoReserva(Enum):
    PADRAO = "PADRAO"
    VIP = "VIP"
    EVENTO = "EVENTO"


class StatusReserva(Enum):
    CONFIRMADA = "CONFIRMADA"
    EM_ESPERA = "EM_ESPERA"
    CONCLUIDA = "CONCLUIDA"
    CANCELADA = "CANCELADA"


TRANSICOES = {
    StatusReserva.EM_ESPERA: {StatusReserva.CONFIRMADA, StatusReserva.CANCELADA},
    StatusReserva.CONFIRMADA: {StatusReserva.CONCLUIDA, StatusReserva.CANCELADA},
    StatusReserva.CONCLUIDA: set(),
    StatusReserva.CANCELADA: set(),
}