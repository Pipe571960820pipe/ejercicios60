def criba(n):
    es_primo = [True] * (n + 1)
    if n >= 0:
        es_primo[0] = False
    if n >= 1:
        es_primo[1] = False

    p = 2
    while p * p <= n:
        if es_primo[p]:
            for multiplo in range(p * p, n + 1, p):
                es_primo[multiplo] = False
        p += 1

    return [i for i in range(n + 1) if es_primo[i]]


def main():
    n = int(input("Limite N: "))
    if n < 0:
        print("Error: N debe ser no negativo.")
        return
    primos = criba(n)
    print(f"Primos menores o iguales a {n}:")
    print(primos)
    print(f"Cantidad: {len(primos)}")


if __name__ == "__main__":
    main()
