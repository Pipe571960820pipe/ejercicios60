def fibonacci_iterativo(n):
    if n < 2:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


def fibonacci_recursivo(n, contador):
    contador[0] += 1
    if n < 2:
        return n
    return fibonacci_recursivo(n - 1, contador) + fibonacci_recursivo(n - 2, contador)


def main():
    n = int(input("Valor de n: "))
    if n < 0:
        print("Error: n debe ser no negativo.")
        return

    iterativo = fibonacci_iterativo(n)
    contador = [0]
    recursivo = fibonacci_recursivo(n, contador)

    print(f"Fibonacci iterativo({n}) = {iterativo}")
    print(f"Fibonacci recursivo({n}) = {recursivo}")
    print(f"Llamadas recursivas realizadas: {contador[0]}")


if __name__ == "__main__":
    main()
