import itertools

from enums import StatusReserva
from politicas import BestFit
from reserva import Reserva


class Restaurante:
    def __init__(self, politica=None):
        self._politica = politica or BestFit()
        self._mesas = []
        self._reservas = []
        self._sequencia = itertools.count(1)  # ordem de chegada

    def cadastrar_mesa(self, mesa):
        if any(m.numero == mesa.numero for m in self._mesas):
            raise ValueError("Já existe uma mesa com esse número.")
        self._mesas.append(mesa)

    def consultar_disponiveis(self, data, turno, minimo=1):
        ocupadas = [
            r.mesa for r in self._reservas
            if r.status is StatusReserva.CONFIRMADA
            and r.data == data and r.turno == turno
        ]
        livres = [
            m for m in self._mesas
            if m.ativa and m not in ocupadas and m.capacidade >= minimo
        ]
        return sorted(livres, key=lambda m: m.numero)

    def criar_reserva(self, nome, contato, data, turno, pessoas):
        reserva = Reserva(nome, contato, data, turno, pessoas,
                          sequencia=next(self._sequencia))
        livres = self.consultar_disponiveis(data, turno, pessoas)
        mesa = self._politica.escolher(livres, pessoas)
        if mesa is not None:
            reserva.confirmar(mesa)
        # sem mesa adequada: a reserva continua EM_ESPERA (fila)
        self._reservas.append(reserva)
        return reserva

    def fila(self, data, turno):
        """Reservas em espera daquela data e turno, em ordem de chegada."""
        em_espera = [
            r for r in self._reservas
            if r.status is StatusReserva.EM_ESPERA
            and r.data == data and r.turno == turno
        ]
        return sorted(em_espera, key=lambda r: r.sequencia)

    def concluir(self, reserva):
        mesa = reserva.mesa  # guardar antes: cancelar() limpa a mesa
        reserva.concluir()
        self._promover(reserva.data, reserva.turno, mesa)

    def cancelar(self, reserva):
        tinha_mesa = reserva.status is StatusReserva.CONFIRMADA
        mesa = reserva.mesa
        reserva.cancelar()
        if tinha_mesa:  # sair da fila não libera mesa nenhuma
            self._promover(reserva.data, reserva.turno, mesa)

    def _promover(self, data, turno, mesa):
        """Dá a mesa liberada ao primeiro da fila (mesma data e turno) que couber.
        Quem não cabe é pulado, mas mantém a posição."""
        if not mesa.ativa:
            return
        for reserva in self.fila(data, turno):
            if self._politica.pode_alocar(mesa, reserva.pessoas):
                reserva.confirmar(mesa)
                return