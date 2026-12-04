def es_primo(numero):
    if numero < 2:
        return False
    divisor = 2
    while divisor * divisor <= numero:
        if numero % divisor == 0:
            return False
        divisor += 1
    return True


def main():
    inicio = int(input("Inicio del rango: "))
    fin = int(input("Fin del rango: "))

    if inicio > fin:
        inicio, fin = fin, inicio

    primos = []
    for numero in range(inicio, fin + 1):
        if es_primo(numero):
            primos.append(numero)

    print(f"Primos entre {inicio} y {fin}:")
    print(primos)
    print(f"Cantidad total: {len(primos)}")


if __name__ == "__main__":
    main()
