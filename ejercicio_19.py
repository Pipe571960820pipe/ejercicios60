import random
import string


def main():
    longitud = int(input("Longitud de la contrasena (minimo 8): "))
    if longitud < 8:
        print("Error: la longitud minima es 8.")
        return

    usar_mayusculas = input("Incluir mayusculas? (s/n): ").lower() == "s"
    usar_minusculas = input("Incluir minusculas? (s/n): ").lower() == "s"
    usar_numeros = input("Incluir numeros? (s/n): ").lower() == "s"
    usar_simbolos = input("Incluir simbolos? (s/n): ").lower() == "s"

    grupos = []
    if usar_mayusculas:
        grupos.append(string.ascii_uppercase)
    if usar_minusculas:
        grupos.append(string.ascii_lowercase)
    if usar_numeros:
        grupos.append(string.digits)
    if usar_simbolos:
        grupos.append(string.punctuation)

    if not grupos:
        print("Error: debe seleccionar al menos un tipo de caracter.")
        return
    if longitud < len(grupos):
        print("Error: la longitud es menor que la cantidad de tipos seleccionados.")
        return

    caracteres = []
    for grupo in grupos:
        caracteres.append(random.choice(grupo))

    todos = "".join(grupos)
    while len(caracteres) < longitud:
        caracteres.append(random.choice(todos))

    random.shuffle(caracteres)
    contrasena = "".join(caracteres)

    puntaje = len(grupos)
    if longitud >= 12:
        puntaje += 1
    if longitud >= 16:
        puntaje += 1

    if puntaje >= 6:
        fortaleza = "Muy fuerte"
    elif puntaje >= 4:
        fortaleza = "Fuerte"
    elif puntaje >= 3:
        fortaleza = "Media"
    else:
        fortaleza = "Debil"

    print(f"Contrasena generada: {contrasena}")
    print(f"Fortaleza estimada: {fortaleza}")


if __name__ == "__main__":
    main()
