import math


def main():
    hora_entrada = int(input("Hora de entrada (0-23): "))
    minuto_entrada = int(input("Minuto de entrada (0-59): "))
    hora_salida = int(input("Hora de salida (0-23): "))
    minuto_salida = int(input("Minuto de salida (0-59): "))

    if not (0 <= hora_entrada < 24 and 0 <= minuto_entrada < 60):
        print("Error: hora de entrada invalida.")
        return
    if not (0 <= hora_salida < 24 and 0 <= minuto_salida < 60):
        print("Error: hora de salida invalida.")
        return

    entrada = hora_entrada * 60 + minuto_entrada
    salida = hora_salida * 60 + minuto_salida
    if salida < entrada:
        salida += 24 * 60

    permanencia = salida - entrada

    if permanencia <= 60:
        tarifa = 3500
    else:
        fracciones = math.ceil((permanencia - 60) / 15)
        tarifa = 3500 + fracciones * 1000

    print(f"\nMinutos totales: {permanencia}")
    print(f"Valor a pagar: ${tarifa:,.0f}")


if __name__ == "__main__":
    main()
