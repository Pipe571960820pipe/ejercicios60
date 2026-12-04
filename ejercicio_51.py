def main():
    dias = int(input("Dias de mora: "))
    if dias < 0:
        print("Error: los dias no pueden ser negativos.")
        return

    if dias == 0:
        print("No hay multa.")
        return

    primeros = min(dias, 5)
    adicionales = max(0, dias - 5)

    multa_base = primeros * 2000
    multa_agravada = adicionales * 4000
    sancion = 20000 if dias > 15 else 0

    total = multa_base + multa_agravada + sancion

    print("\nLiquidacion de multa:")
    print(f"  Dias de mora: {dias}")
    print(f"  Primeros 5 dias: ${multa_base:,.0f}")
    print(f"  Dias adicionales: ${multa_agravada:,.0f}")
    if sancion:
        print(f"  Sancion administrativa: ${sancion:,.0f}")
        print("  Usuario suspendido.")
    print(f"  Total a pagar: ${total:,.0f}")


if __name__ == "__main__":
    main()
