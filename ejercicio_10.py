def desplazar(texto, clave, sentido):
    resultado = []
    for caracter in texto:
        if caracter.isupper():
            base = ord("A")
            resultado.append(chr((ord(caracter) - base + sentido * clave) % 26 + base))
        elif caracter.islower():
            base = ord("a")
            resultado.append(chr((ord(caracter) - base + sentido * clave) % 26 + base))
        else:
            resultado.append(caracter)
    return "".join(resultado)


def cifrar(texto, clave):
    return desplazar(texto, clave, 1)


def descifrar(texto, clave):
    return desplazar(texto, clave, -1)


def main():
    mensaje = input("Mensaje: ")
    clave = int(input("Desplazamiento (1-25): "))

    if not 1 <= clave <= 25:
        print("Error: la clave debe estar entre 1 y 25.")
        return

    cifrado = cifrar(mensaje, clave)
    descifrado = descifrar(cifrado, clave)

    print(f"Texto cifrado:   {cifrado}")
    print(f"Texto descifrado: {descifrado}")


if __name__ == "__main__":
    main()
