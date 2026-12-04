def subcadena_comun_mas_larga(a, b):
    mejor = ""
    for i in range(len(a)):
        for j in range(i + 1, len(a) + 1):
            subcadena = a[i:j]
            if len(subcadena) > len(mejor) and subcadena in b:
                mejor = subcadena
    return mejor


def main():
    cadena1 = input("Primera cadena: ")
    cadena2 = input("Segunda cadena: ")

    resultado = subcadena_comun_mas_larga(cadena1, cadena2)

    if resultado:
        print(f"Subcadena comun mas larga: '{resultado}'")
        print(f"Longitud: {len(resultado)}")
    else:
        print("No hay subcadena comun.")


if __name__ == "__main__":
    main()
