def main():
    cantidad = int(input("Cantidad de notas: "))
    if cantidad <= 0:
        print("Error: la cantidad debe ser positiva.")
        return

    porcentajes = []
    suma_porcentajes = 0.0
    for i in range(cantidad):
        porcentaje = float(input(f"Porcentaje de la nota {i + 1}: "))
        porcentajes.append(porcentaje)
        suma_porcentajes += porcentaje

    if abs(suma_porcentajes - 100) > 0.01:
        print(f"Error: los porcentajes suman {suma_porcentajes}%, deben sumar 100%.")
        return

    nota_final = 0.0
    for i in range(cantidad):
        nota = float(input(f"Nota {i + 1} (0.0 - 5.0): "))
        if not 0.0 <= nota <= 5.0:
            print("Error: nota fuera de rango.")
            return
        nota_final += nota * porcentajes[i] / 100

    print(f"Nota final: {nota_final:.2f}")


if __name__ == "__main__":
    main()
