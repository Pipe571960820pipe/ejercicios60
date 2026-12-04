def main():
    principal = int(input("Vehiculos en la Via Principal: "))
    secundaria = int(input("Vehiculos en la Via Secundaria: "))

    if principal < 0 or secundaria < 0:
        print("Error: los conteos no pueden ser negativos.")
        return

    if principal >= 2 * secundaria and principal > 0:
        verde_principal = 60
        verde_secundaria = 15
    elif abs(principal - secundaria) < 5:
        verde_principal = 30
        verde_secundaria = 30
    else:
        verde_principal = 45
        verde_secundaria = 30

    print(f"Verde Via Principal: {verde_principal} segundos")
    print(f"Verde Via Secundaria: {verde_secundaria} segundos")


if __name__ == "__main__":
    main()
