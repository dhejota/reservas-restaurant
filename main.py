from enums import Turno
from mesa import Mesa
from restaurante import Restaurante

r = Restaurante()
for numero, capacidade in [(1, 2), (2, 4), (3, 6)]:
    r.cadastrar_mesa(Mesa(numero, capacidade))

data = "2026-12-10"

a = r.criar_reserva("Ana", "x", data, Turno.JANTAR, 3)
print("Ana:", a.status.name, "mesa", a.mesa.numero)        # mesa 2 (Best-Fit)

b = r.criar_reserva("Bia", "x", data, Turno.JANTAR, 6)
print("Bia:", b.status.name, "mesa", b.mesa.numero)        # mesa 3

c = r.criar_reserva("Caio", "x", data, Turno.JANTAR, 5)
print("Caio:", c.status.name, "mesa", c.mesa)               # EM_ESPERA, sem mesa

r.cancelar(b)  # libera a mesa 3 e promove o Caio
print("Caio depois:", c.status.name, "mesa", c.mesa.numero)