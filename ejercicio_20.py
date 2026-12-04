def normalizar(texto):
    texto = texto.lower().replace(" ", "")
    resultado = []
    for caracter in texto:
        if caracter.isalnum():
            resultado.append(caracter)
    return "".join(resultado)


def es_palindromo(texto):
    limpio = normalizar(texto)
    return limpio == limpio[::-1]


def son_anagramas(palabra1, palabra2):
    return sorted(normalizar(palabra1)) == sorted(normalizar(palabra2))


def main():
    frase = input("Frase o palabra para palindromo: ")
    print("Es palindromo." if es_palindromo(frase) else "No es palindromo.")

    p1 = input("Primera palabra para anagrama: ")
    p2 = input("Segunda palabra para anagrama: ")
    print("Son anagramas." if son_anagramas(p1, p2) else "No son anagramas.")


if __name__ == "__main__":
    main()
