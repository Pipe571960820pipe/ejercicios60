def main():
    filas = int(input("Numero de filas: "))
    if filas <= 0:
        print("Error: el numero de filas debe ser positivo.")
        return

    triangulo = []
    for i in range(filas):
        fila = [1] * (i + 1)
        for j in range(1, i):
            fila[j] = triangulo[i - 1][j - 1] + triangulo[i - 1][j]
        triangulo.append(fila)

    ancho = len(" ".join(str(v) for v in triangulo[-1]))
    for fila in triangulo:
        texto = " ".join(str(v) for v in fila)
        print(texto.center(ancho))


if __name__ == "__main__":
    main()
