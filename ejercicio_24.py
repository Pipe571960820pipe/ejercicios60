def leer_matriz(filas, columnas, nombre):
    matriz = []
    print(f"Matriz {nombre}:")
    for i in range(filas):
        fila = []
        for j in range(columnas):
            fila.append(float(input(f"  [{i}][{j}]: ")))
        matriz.append(fila)
    return matriz


def multiplicar(a, b):
    filas = len(a)
    columnas = len(b[0])
    comun = len(b)
    resultado = []
    for i in range(filas):
        fila = []
        for j in range(columnas):
            suma = 0
            for k in range(comun):
                suma += a[i][k] * b[k][j]
            fila.append(suma)
        resultado.append(fila)
    return resultado


def main():
    m = int(input("Filas de A: "))
    n = int(input("Columnas de A: "))
    p = int(input("Filas de B: "))
    q = int(input("Columnas de B: "))

    if n != p:
        print("Error: las columnas de A deben ser iguales a las filas de B.")
        return

    a = leer_matriz(m, n, "A")
    b = leer_matriz(p, q, "B")
    c = multiplicar(a, b)

    print("\nMatriz resultante C:")
    for fila in c:
        print("  ".join(f"{valor:8.2f}" for valor in fila))


if __name__ == "__main__":
    main()
