class BestFit:

    def __init__(self, tolerancia_sobra=None):
        if tolerancia_sobra is not None and tolerancia_sobra < 0:
            raise ValueError("A tolerância não pode ser negativa.")
        self.tolerancia = tolerancia_sobra

    def pode_alocar(self, mesa, pessoas):
        sobra = mesa.capacidade - pessoas
        return sobra >= 0 and (self.tolerancia is None or sobra <= self.tolerancia)

    def escolher(self, mesas_disponiveis, pessoas):
        elegiveis = [m for m in mesas_disponiveis if self.pode_alocar(m, pessoas)]
        return min(
            elegiveis,
            key=lambda m: (m.capacidade - pessoas, m.numero),
            default=None,
        )

    """Escolhe a mesa com a menor sobra de cadeiras (capacidade - pessoas).
    Empate: menor número de mesa, para o resultado ser sempre o mesmo.
    tolerancia_sobra (opcional): se a sobra passar do limite, a mesa não serve.
    """
