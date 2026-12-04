def horner(coeficientes, x):
    resultado = 0
    for coeficiente in coeficientes:
        resultado = resultado * x + coeficiente
    return resultado


def main():
    entrada = input("Coeficientes (grado mayor a independiente, separados por espacio): ")
    coeficientes = [float(c) for c in entrada.split()]
    x = float(input("Valor de x: "))

    if not coeficientes:
        print("Error: debe ingresar al menos un coeficiente.")
        return

    print(f"P({x}) = {horner(coeficientes, x):.4f}")


if __name__ == "__main__":
    main()
