import random


def main():
    filas = 10
    columnas = 10
    laberinto = [["#"] * columnas for _ in range(filas)]

    for i in range(1, filas - 1):
        for j in range(1, columnas - 1):
            if random.random() < 0.30:
                laberinto[i][j] = "#"
            else:
                laberinto[i][j] = "."

    laberinto[0][0] = "E"
    laberinto[filas - 1][columnas - 1] = "S"

    print("Laberinto generado:")
    for fila in laberinto:
        print(" ".join(fila))


if __name__ == "__main__":
    main()
