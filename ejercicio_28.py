def busqueda_binaria(lista, clave):
    bajo = 0
    alto = len(lista) - 1
    comparaciones = 0

    while bajo <= alto:
        medio = (bajo + alto) // 2
        comparaciones += 1
        print(f"Subrango [{bajo}, {alto}] - medio {medio} - valor {lista[medio]}")
        if lista[medio] == clave:
            return medio, comparaciones
        if lista[medio] < clave:
            bajo = medio + 1
        else:
            alto = medio - 1
    return -1, comparaciones


def main():
    lista = list(range(0, 200, 2))
    clave = int(input("Valor a buscar: "))

    posicion, comparaciones = busqueda_binaria(lista, clave)

    if posicion != -1:
        print(f"Encontrado en la posicion {posicion}.")
    else:
        print("El valor no esta presente en la lista.")
    print(f"Comparaciones realizadas: {comparaciones}")


if __name__ == "__main__":
    main()
