import random


def jugar_turno(posicion, nombre):
    while True:
        dado = random.randint(1, 6)
        posicion += dado
        print(f"{nombre} saca {dado} -> posicion {posicion}")
        if posicion >= 50:
            return posicion, True
        if posicion in (15, 30, 45):
            posicion -= 5
            print(f"  {nombre} cae en trampa, retrocede a {posicion}")
        if dado != 6:
            break
    return posicion, False


def main():
    pos1 = 0
    pos2 = 0

    while True:
        pos1, gano1 = jugar_turno(pos1, "Jugador 1")
        if gano1:
            print("Gana el Jugador 1!")
            break
        pos2, gano2 = jugar_turno(pos2, "Jugador 2")
        if gano2:
            print("Gana el Jugador 2!")
            break


if __name__ == "__main__":
    main()
