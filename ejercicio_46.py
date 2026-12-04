def convertir(numero, base):
    digitos = "0123456789ABCDEF"
    if numero == 0:
        return "0"
    resultado = []
    while numero > 0:
        resultado.append(digitos[numero % base])
        numero //= base
    return "".join(reversed(resultado))


def main():
    numero = int(input("Numero entero positivo: "))
    if numero < 0:
        print("Error: el numero debe ser positivo.")
        return

    print(f"Binario: {convertir(numero, 2)}")
    print(f"Hexadecimal: {convertir(numero, 16)}")


if __name__ == "__main__":
    main()
