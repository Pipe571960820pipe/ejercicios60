def main():
    matriz = []
    print("Ingrese la matriz 3x3:")
    for i in range(3):
        fila = []
        for j in range(3):
            fila.append(int(input(f"  [{i}][{j}]: ")))
        matriz.append(fila)

    constante = sum(matriz[0])
    es_magica = True

    for i in range(3):
        if sum(matriz[i]) != constante:
            es_magica = False

    for j in range(3):
        suma_columna = 0
        for i in range(3):
            suma_columna += matriz[i][j]
        if suma_columna != constante:
            es_magica = False

    diagonal_principal = matriz[0][0] + matriz[1][1] + matriz[2][2]
    diagonal_secundaria = matriz[0][2] + matriz[1][1] + matriz[2][0]
    if diagonal_principal != constante or diagonal_secundaria != constante:
        es_magica = False

    print(f"Constante magica: {constante}")
    print("La matriz ES un cuadrado magico." if es_magica else "La matriz NO es un cuadrado magico.")


if __name__ == "__main__":
    main()
