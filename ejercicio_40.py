def main():
    meta = float(input("Meta de ahorro: "))
    abono = float(input("Abono mensual: "))

    if meta <= 0 or abono <= 0:
        print("Error: la meta y el abono deben ser positivos.")
        return

    saldo = 0.0
    mes = 0

    print(f"{'Mes':>4} {'Abono':>12} {'Saldo':>14} {'% Meta':>10}")
    while saldo < meta:
        mes += 1
        abono_mes = abono
        if saldo + abono_mes > meta:
            abono_mes = meta - saldo
        saldo += abono_mes
        porcentaje = saldo / meta * 100
        print(f"{mes:>4} {abono_mes:>12,.2f} {saldo:>14,.2f} {porcentaje:>9.2f}%")

    print(f"\nMeta alcanzada en {mes} meses.")


if __name__ == "__main__":
    main()
