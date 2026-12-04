def main():
    tasas = {"USD": 4000.0, "EUR": 4300.0, "JPY": 27.0}
    simbolos = {"USD": "$", "EUR": "EUR ", "JPY": "JPY "}

    cop = float(input("Cantidad en pesos colombianos (COP): "))
    if cop < 0:
        print("Error: la cantidad no puede ser negativa.")
        return

    print("1. Dolares (USD)")
    print("2. Euros (EUR)")
    print("3. Yenes (JPY)")
    opcion = input("Seleccione divisa: ").strip()

    divisas = {"1": "USD", "2": "EUR", "3": "JPY"}
    if opcion not in divisas:
        print("Opcion invalida.")
        return

    divisa = divisas[opcion]
    equivalente = cop / tasas[divisa]

    print("\nEquivalencias:")
    for nombre, tasa in tasas.items():
        print(f"  {nombre}: {simbolos[nombre]}{cop / tasa:,.2f}")

    print(f"\nSeleccion: {simbolos[divisa]}{equivalente:,.2f}")


if __name__ == "__main__":
    main()
