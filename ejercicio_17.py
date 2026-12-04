def comprimir(cadena):
    if not cadena:
        return ""

    resultado = []
    actual = cadena[0]
    contador = 1

    for caracter in cadena[1:]:
        if caracter == actual:
            contador += 1
        else:
            resultado.append(actual + str(contador))
            actual = caracter
            contador = 1
    resultado.append(actual + str(contador))
    return "".join(resultado)


def descomprimir(cadena):
    resultado = []
    i = 0
    while i < len(cadena):
        caracter = cadena[i]
        i += 1
        numero = ""
        while i < len(cadena) and cadena[i].isdigit():
            numero += cadena[i]
            i += 1
        resultado.append(caracter * int(numero))
    return "".join(resultado)


def main():
    original = input("Cadena a comprimir: ")
    comprimida = comprimir(original)
    recuperada = descomprimir(comprimida)

    print(f"Original:    {original} ({len(original)} caracteres)")
    print(f"Comprimida:  {comprimida} ({len(comprimida)} caracteres)")
    print(f"Descomprimida: {recuperada}")

    if original:
        porcentaje = (1 - len(comprimida) / len(original)) * 100
        print(f"Compresion lograda: {porcentaje:.2f}%")


if __name__ == "__main__":
    main()
