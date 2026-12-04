def main():
    monto = float(input("Monto del prestamo: "))
    tasa = float(input("Tasa de interes mensual (%): ")) / 100
    plazo = int(input("Plazo en meses: "))

    if monto <= 0 or plazo <= 0 or tasa < 0:
        print("Error: datos invalidos.")
        return

    if tasa == 0:
        cuota = monto / plazo
    else:
        cuota = monto * tasa / (1 - (1 + tasa) ** (-plazo))

    print(f"\nCuota mensual: ${cuota:,.2f}")
    print(f"{'Periodo':>7} {'Saldo Inicial':>15} {'Cuota':>12} {'Interes':>12} {'Abono Capital':>15} {'Saldo Final':>15}")

    saldo = monto
    for periodo in range(1, plazo + 1):
        interes = saldo * tasa
        abono = cuota - interes
        saldo_final = saldo - abono

        if periodo == plazo:
            abono = saldo
            cuota_periodo = saldo + interes
            saldo_final = 0.0
        else:
            cuota_periodo = cuota

        print(f"{periodo:>7} {saldo:>15,.2f} {cuota_periodo:>12,.2f} {interes:>12,.2f} {abono:>15,.2f} {saldo_final:>15,.2f}")
        saldo = saldo_final


if __name__ == "__main__":
    main()
