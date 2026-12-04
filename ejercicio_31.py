def esta_balanceada(expresion):
    pares = {")": "(", "]": "[", "}": "{"}
    pila = []

    for simbolo in expresion:
        if simbolo in "([{":
            pila.append(simbolo)
        elif simbolo in pares:
            if not pila or pila[-1] != pares[simbolo]:
                return False
            pila.pop()

    return len(pila) == 0


def main():
    expresion = input("Expresion matematica: ")
    if esta_balanceada(expresion):
        print("La expresion esta correctamente balanceada.")
    else:
        print("La expresion NO esta balanceada.")


if __name__ == "__main__":
    main()
