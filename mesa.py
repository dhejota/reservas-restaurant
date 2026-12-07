class Mesa:
    def __init__(self, numero: int, capacidade: int):
        if capacidade <= 0:
            raise ValueError("A capacidade da mesa deve ser maior que zero.")
        self._numero = numero
        self._capacidade = capacidade
        self._ativa = True

    @property
    def numero(self):
        return self._numero

    @property
    def capacidade(self):
        return self._capacidade

    @property
    def ativa(self):
        return self._ativa

    def desativar(self):
        self._ativa = False

    def ativar(self):
        self._ativa = True