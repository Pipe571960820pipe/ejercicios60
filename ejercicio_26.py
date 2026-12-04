def main():
    consumo = float(input("Consumo total: "))
    porcentaje = float(input("Porcentaje de propina: "))
    personas = int(input("Cantidad de personas: "))

    if consumo < 0 or porcentaje < 0:
        print("Error: los valores no pueden ser negativos.")
        return
    if personas <= 0:
        print("Error: debe haber al menos una persona.")
        return

    propina = consumo * porcentaje / 100
    total = consumo + propina
    cuota = total / personas

    print(f"Propina: ${propina:,.2f}")
    print(f"Total a pagar: ${total:,.2f}")
    print(f"Cuota por persona: ${cuota:,.2f}")


if __name__ == "__main__":
    main()
