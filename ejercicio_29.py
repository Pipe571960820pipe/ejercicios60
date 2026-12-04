def factorizar(numero):
    factores = []
    divisor = 2
    while numero > 1:
        while numero % divisor == 0:
            factores.append(divisor)
            numero //= divisor
        divisor += 1
    return factores


def main():
    numero = int(input("Numero entero mayor que 1: "))
    if numero <= 1:
        print("Error: el numero debe ser mayor que 1.")
        return

    factores = factorizar(numero)
    expresion = " x ".join(str(f) for f in factores)
    print(f"{numero} = {expresion}")


if __name__ == "__main__":
    main()
