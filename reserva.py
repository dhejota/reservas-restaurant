from enums import StatusReserva, TipoReserva, TRANSICOES


class Reserva:
    def __init__(self, nome, contato, data, turno, pessoas,
                 tipo=TipoReserva.PADRAO, sequencia=0):
        if pessoas <= 0:
            raise ValueError("A quantidade de pessoas deve ser maior que zero.")
        self.nome = nome
        self.contato = contato
        self.data = data
        self.turno = turno
        self.pessoas = pessoas
        self.tipo = tipo
        self.sequencia = sequencia
        self._status = StatusReserva.EM_ESPERA
        self._mesa = None  # só ganha mesa ao ser confirmada

    @property
    def status(self):
        return self._status

    @property
    def mesa(self):
        return self._mesa

    def _transitar(self, novo_status):
        if novo_status not in TRANSICOES[self._status]:
            raise ValueError(
                f"Transição inválida: {self._status.name} -> {novo_status.name}"
            )
        self._status = novo_status

    def confirmar(self, mesa):
        if mesa.capacidade < self.pessoas:
            raise ValueError("A mesa não comporta essa quantidade de pessoas.")
        self._transitar(StatusReserva.CONFIRMADA)
        self._mesa = mesa

    def concluir(self):
        self._transitar(StatusReserva.CONCLUIDA)

    def cancelar(self):
        self._transitar(StatusReserva.CANCELADA)
        self._mesa = None