from enums import Turno
from mesa import Mesa
from restaurante import Restaurante

# opção digitada -> valor do enum (ajuste se seu enum tiver outros nomes)
TURNOS = {
    "1": Turno.ALMOCO,
    "2": Turno.JANTAR,
}


def mostrar_menu():
    print("\n=== MENU ===")
    print("1. Cadastrar mesa")
    print("2. Criar reserva")
    print("3. Cancelar reserva")
    print("4. Ver fila")
    print("0. Sair")


def ler_inteiro(mensagem):
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("Digite um número válido.")


def ler_turno():
    while True:
        print("Turno: 1. Almoço  2. Jantar")
        opcao = input("Escolha o turno: ").strip()
        if opcao in TURNOS:
            return TURNOS[opcao]
        print("Turno inválido.")


def ler_data_turno():
    data = input("Data (AAAA-MM-DD, ex: 2026-12-10): ").strip()
    turno = ler_turno()
    return data, turno


def cadastrar_mesa(restaurante):
    numero = ler_inteiro("Número da mesa: ")
    capacidade = ler_inteiro("Capacidade: ")
    try:
        restaurante.cadastrar_mesa(Mesa(numero, capacidade))
        print("Mesa cadastrada!")
    except ValueError as erro:
        print(f"Erro: {erro}")


def criar_reserva(restaurante, reservas):
    nome = input("Nome do cliente: ").strip()
    contato = input("Contato: ").strip()
    data, turno = ler_data_turno()
    pessoas = ler_inteiro("Quantidade de pessoas: ")

    try:
        reserva = restaurante.criar_reserva(nome, contato, data, turno, pessoas)
    except ValueError as erro:
        print(f"Erro: {erro}")
        return

    reservas.append(reserva)
    if reserva.mesa is not None:
        print(f"Reserva confirmada na mesa {reserva.mesa.numero}!")
    else:
        print("Sem mesa disponível: reserva em espera (fila).")


def cancelar_reserva(restaurante, reservas):
    if not reservas:
        print("Nenhuma reserva criada ainda.")
        return

    for i, r in enumerate(reservas, start=1):
        print(f"{i}. {r.nome} - {r.data} ({r.turno.name}) - {r.status.name}")

    escolha = ler_inteiro("Número da reserva a cancelar: ")
    if not 1 <= escolha <= len(reservas):
        print("Reserva inexistente.")
        return

    try:
        restaurante.cancelar(reservas[escolha - 1])
        print("Reserva cancelada!")
    except ValueError as erro:
        print(f"Erro: {erro}")


def ver_fila(restaurante):
    data, turno = ler_data_turno()
    fila = restaurante.fila(data, turno)

    if not fila:
        print("Fila vazia.")
        return

    for posicao, r in enumerate(fila, start=1):
        print(f"{posicao}. {r.nome} - {r.pessoas} pessoa(s)")


def main():
    restaurante = Restaurante()
    reservas = []

    while True:
        mostrar_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_mesa(restaurante)
        elif opcao == "2":
            criar_reserva(restaurante, reservas)
        elif opcao == "3":
            cancelar_reserva(restaurante, reservas)
        elif opcao == "4":
            ver_fila(restaurante)
        elif opcao == "0":1
            print("Até logo!")
            break
        else:
            print("Opção inválida, tente de novo.")


if __name__ == "__main__":
    main()