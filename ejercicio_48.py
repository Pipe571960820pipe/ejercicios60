def main():
    nodos = 10
    temperaturas = [100.0] + [25.0] * (nodos - 2) + [0.0]
    pasos = int(input("Numero de pasos de tiempo K: "))

    if pasos < 0:
        print("Error: K debe ser no negativo.")
        return

    for _ in range(pasos):
        nueva = temperaturas[:]
        for i in range(1, nodos - 1):
            nueva[i] = (temperaturas[i - 1] + temperaturas[i + 1]) / 2
        temperaturas = nueva

    print("Distribucion final de temperaturas:")
    for i, valor in enumerate(temperaturas):
        print(f"  Nodo {i}: {valor:.2f} C")


if __name__ == "__main__":
    main()
