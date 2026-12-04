def main():
    saldo = 1000000
    billetes = [100000, 50000, 20000, 10000]

    monto = int(input("Monto a retirar: "))

    if monto <= 0:
        print("Error: el monto debe ser positivo.")
        return
    if monto > saldo:
        print("Error: saldo insuficiente.")
        return
    if monto % 10000 != 0:
        print("Error: el monto debe ser multiplo de $10.000.")
        return

    restante = monto
    print(f"Retiro de ${monto:,.0f}:")
    for denominacion in billetes:
        cantidad = restante // denominacion
        if cantidad > 0:
            print(f"  {cantidad} billete(s) de ${denominacion:,.0f}")
        restante %= denominacion

    saldo -= monto
    print(f"Saldo restante: ${saldo:,.0f}")


if __name__ == "__main__":
    main()
