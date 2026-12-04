def a_romano(numero):
    valores = [
        (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
        (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
        (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I"),
    ]
    resultado = []
    for valor, simbolo in valores:
        while numero >= valor:
            resultado.append(simbolo)
            numero -= valor
    return "".join(resultado)


def main():
    numero = int(input("Numero entre 1 y 3999: "))
    if not 1 <= numero <= 3999:
        print("Error: el numero debe estar entre 1 y 3999.")
        return
    print(f"{numero} = {a_romano(numero)}")


if __name__ == "__main__":
    main()
