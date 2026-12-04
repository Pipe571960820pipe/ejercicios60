def racha_mas_larga(valores, objetivo):
    maxima = 0
    actual = 0
    for valor in valores:
        if valor == objetivo:
            actual += 1
            if actual > maxima:
                maxima = actual
        else:
            actual = 0
    return maxima


def main():
    entrada = input("Ingrese 30 valores (1 o 0) separados por espacio: ")
    valores = [int(x) for x in entrada.split()]

    if len(valores) != 30 or any(v not in (0, 1) for v in valores):
        print("Error: debe ingresar exactamente 30 valores entre 0 y 1.")
        return

    cumplidos = valores.count(1)
    racha_cumplimiento = racha_mas_larga(valores, 1)
    racha_incumplimiento = racha_mas_larga(valores, 0)
    porcentaje = cumplidos / 30 * 100

    print(f"Dias cumplidos: {cumplidos}")
    print(f"Racha mas larga de cumplimiento: {racha_cumplimiento} dias")
    print(f"Racha mas larga de incumplimiento: {racha_incumplimiento} dias")
    print(f"Porcentaje de exito mensual: {porcentaje:.2f}%")


if __name__ == "__main__":
    main()
