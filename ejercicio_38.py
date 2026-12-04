import re


def censurar(texto, prohibidas):
    resultado = texto
    for palabra in prohibidas:
        patron = re.compile(r"\b" + re.escape(palabra) + r"\b", re.IGNORECASE)
        resultado = patron.sub(lambda m: "*" * len(m.group(0)), resultado)
    return resultado


def main():
    prohibidas = ["tonto", "idiota", "estupido", "tonta"]
    comentario = input("Comentario: ")
    print(censurar(comentario, prohibidas))


if __name__ == "__main__":
    main()
