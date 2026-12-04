def evaluar_rpn(expresion):
    pila = []
    for token in expresion.split():
        if token in ("+", "-", "*", "/"):
            if len(pila) < 2:
                raise ValueError("Expresion invalida: faltan operandos.")
            derecho = pila.pop()
            izquierdo = pila.pop()
            if token == "+":
                pila.append(izquierdo + derecho)
            elif token == "-":
                pila.append(izquierdo - derecho)
            elif token == "*":
                pila.append(izquierdo * derecho)
            else:
                if derecho == 0:
                    raise ZeroDivisionError("Division por cero.")
                pila.append(izquierdo / derecho)
        else:
            pila.append(float(token))

    if len(pila) != 1:
        raise ValueError("Expresion invalida.")
    return pila[0]


def main():
    expresion = input("Expresion RPN (ej. 5 3 + 2 *): ")
    try:
        resultado = evaluar_rpn(expresion)
        print(f"Resultado: {resultado}")
    except (ValueError, ZeroDivisionError) as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
