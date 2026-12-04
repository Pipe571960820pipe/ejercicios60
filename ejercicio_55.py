import math


def main():
    cantidad = int(input("Cantidad de datos: "))
    if cantidad <= 0:
        print("Error: la cantidad debe ser positiva.")
        return

    datos = []
    for i in range(cantidad):
        datos.append(float(input(f"Dato {i + 1}: ")))

    media = sum(datos) / cantidad

    suma_cuadrados = 0.0
    for valor in datos:
        suma_cuadrados += (valor - media) ** 2

    varianza_poblacional = suma_cuadrados / cantidad
    desviacion_poblacional = math.sqrt(varianza_poblacional)

    if cantidad > 1:
        varianza_muestral = suma_cuadrados / (cantidad - 1)
        desviacion_muestral = math.sqrt(varianza_muestral)
    else:
        varianza_muestral = 0.0
        desviacion_muestral = 0.0

    print(f"\nMedia: {media:.4f}")
    print(f"Varianza poblacional: {varianza_poblacional:.4f}")
    print(f"Desviacion estandar poblacional: {desviacion_poblacional:.4f}")
    print(f"Varianza muestral: {varianza_muestral:.4f}")
    print(f"Desviacion estandar muestral: {desviacion_muestral:.4f}")


if __name__ == "__main__":
    main()
