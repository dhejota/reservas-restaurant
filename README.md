# Reservas Restaurante

Sistema de reservas de mesas para restaurante, feito em Python. Ele escolhe a mesa mais adequada para cada reserva e mantém uma fila de espera quando não há mesa disponível.

## Funcionalidades

- Cadastro de mesas (número e capacidade)
- Criação de reservas por data e turno (almoço ou jantar)
- Escolha automática da mesa pela política **Best-Fit** (a menor mesa que comporta o grupo)
- Fila de espera em ordem de chegada, separada por data e turno
- Cancelamento e conclusão de reservas
- Promoção automática: quando uma mesa é liberada, o primeiro da fila que couber nela é confirmado
- Menu interativo no terminal

## Estrutura do projeto

| Arquivo | Descrição |
|---|---|
| `restaurante.py` | Classe `Restaurante`, com a lógica principal |
| `mesa.py` | Classe `Mesa` |
| `reserva.py` | Classe `Reserva` |
| `politicas.py` | Políticas de escolha de mesa (Best-Fit) |
| `enums.py` | Enums `StatusReserva` e `Turno` |
| `menu.py` | Menu interativo no terminal |
| `main.py` | Exemplo de uso com um cenário pronto |
| `test/` | Testes automatizados |

## Como rodar

Requer Python 3.

```
git clone https://github.com/dhejota/reservas-restaurant.git
cd reservas-restaurant
python menu.py
```

Para ver o cenário de exemplo:

```
python main.py
```

## Como usar o menu

```
=== MENU ===
1. Cadastrar mesa
2. Criar reserva
3. Cancelar reserva
4. Ver fila
0. Sair
```

1. Cadastre algumas mesas (opção 1).
2. Crie reservas (opção 2). A data deve ser digitada no formato `AAAA-MM-DD`, por exemplo `2026-12-10`.
3. Se não houver mesa adequada, a reserva vai para a fila. Use a opção 4 para vê-la.
4. Ao cancelar uma reserva confirmada (opção 3), a mesa liberada é dada ao primeiro da fila que couber.

## Testes

Instale o pytest e rode na pasta do projeto:

```
pip install pytest
pytest
```

## Autor

[dhejota](https://github.com/dhejota)