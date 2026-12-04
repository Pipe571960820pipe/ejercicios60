def main():
    numero = int(input("Numero entero: "))
    print(f"Tabla de multiplicar del {numero}:")
    for i in range(1, 13):
        print(f"{numero:2d} x {i:2d} = {numero * i:4d}")


if __name__ == "__main__":
    main()
