import string


def main():
    texto = input("Ingrese una cadena de texto: ")
    total = len(texto)
    if total == 0:
        print("La cadena esta vacia.")
        return

    vocales_set = set("aeiouAEIOU")
    vocales = 0
    consonantes = 0
    digitos = 0
    espacios = 0
    puntuacion = 0

    for caracter in texto:
        if caracter in vocales_set:
            vocales += 1
        elif caracter.isalpha():
            consonantes += 1
        elif caracter.isdigit():
            digitos += 1
        elif caracter.isspace():
            espacios += 1
        elif caracter in string.punctuation:
            puntuacion += 1

    categorias = [
        ("Vocales", vocales),
        ("Consonantes", consonantes),
        ("Digitos", digitos),
        ("Espacios", espacios),
        ("Puntuacion", puntuacion),
    ]

    print(f"Total de caracteres: {total}")
    for nombre, cantidad in categorias:
        print(f"  {nombre}: {cantidad} ({cantidad / total * 100:.2f}%)")


if __name__ == "__main__":
    main()
