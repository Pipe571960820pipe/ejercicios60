import random


def selection_sort(lista):
    n = len(lista)
    for i in range(n - 1):
        minimo = i
        for j in range(i + 1, n):
            if lista[j] < lista[minimo]:
                minimo = j
        if minimo != i:
            lista[i], lista[minimo] = lista[minimo], lista[i]
            print(f"Intercambio posiciones {i} y {minimo}: {lista}")


def main():
    lista = [random.randint(1, 100) for _ in range(20)]
    print(f"Lista original: {lista}")
    selection_sort(lista)
    print(f"Lista ordenada: {lista}")


if __name__ == "__main__":
    main()
