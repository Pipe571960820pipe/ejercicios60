def pedir_corte(nombre):
    cantidad = int(input(f"Cantidad de evaluaciones del {nombre}: "))
    acumulado = 0.0
    suma_pesos = 0.0
    for i in range(cantidad):
        nota = float(input(f"  Nota {i + 1}: "))
        peso = float(input(f"  Porcentaje de la nota {i + 1} (0-100): "))
        acumulado += nota * peso / 100
        suma_pesos += peso
    if abs(suma_pesos - 100) > 0.01:
        print(f"Advertencia: los porcentajes del {nombre} suman {suma_pesos}%.")
    return acumulado


def main():
    corte1 = pedir_corte("Corte 1")
    corte2 = pedir_corte("Corte 2")
    corte3 = pedir_corte("Corte 3")

    final = corte1 * 0.30 + corte2 * 0.30 + corte3 * 0.40

    if final >= 3.0:
        estado = "Aprueba"
    elif final >= 2.0:
        estado = "Habilita"
    else:
        estado = "Reprueba"

    print(f"\nNota Corte 1: {corte1:.2f}")
    print(f"Nota Corte 2: {corte2:.2f}")
    print(f"Nota Corte 3: {corte3:.2f}")
    print(f"Nota final: {final:.2f} -> {estado}")

    requerida = (3.0 - corte1 * 0.30 - corte2 * 0.30) / 0.40
    if requerida <= 0:
        print("Con los dos primeros cortes ya se alcanza la aprobacion.")
    elif requerida > 5.0:
        print("No es posible aprobar con solo el Corte 3.")
    else:
        print(f"Para aprobar necesita {requerida:.2f} en el Corte 3.")


if __name__ == "__main__":
    main()
