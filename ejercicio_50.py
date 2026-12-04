def main():
    a = float(input("Lado a: "))
    b = float(input("Lado b: "))
    c = float(input("Lado c: "))

    if a <= 0 or b <= 0 or c <= 0:
        print("Error: los lados deben ser positivos.")
        return

    if a + b <= c or a + c <= b or b + c <= a:
        print("Los lados NO forman un triangulo valido.")
        return

    if a == b == c:
        clasificacion = "Equilatero"
    elif a == b or a == c or b == c:
        clasificacion = "Isosceles"
    else:
        clasificacion = "Escaleno"

    lados = sorted([a, b, c])
    if abs(lados[0] ** 2 + lados[1] ** 2 - lados[2] ** 2) < 1e-9:
        angulo = "y ademas es Rectangulo"
    else:
        angulo = "y no es Rectangulo"

    print(f"Triangulo valido: {clasificacion} {angulo}")


if __name__ == "__main__":
    main()
