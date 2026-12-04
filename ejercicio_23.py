import math


def circulo():
    radio = float(input("Radio: "))
    return math.pi * radio ** 2, 2 * math.pi * radio


def triangulo():
    a = float(input("Lado a: "))
    b = float(input("Lado b: "))
    c = float(input("Lado c: "))
    semiperimetro = (a + b + c) / 2
    area = math.sqrt(semiperimetro * (semiperimetro - a) * (semiperimetro - b) * (semiperimetro - c))
    return area, a + b + c


def rectangulo():
    base = float(input("Base: "))
    altura = float(input("Altura: "))
    return base * altura, 2 * (base + altura)


def trapecio():
    base_mayor = float(input("Base mayor: "))
    base_menor = float(input("Base menor: "))
    altura = float(input("Altura: "))
    lado1 = float(input("Lado 1: "))
    lado2 = float(input("Lado 2: "))
    area = (base_mayor + base_menor) * altura / 2
    return area, base_mayor + base_menor + lado1 + lado2


def main():
    print("1. Circulo")
    print("2. Triangulo")
    print("3. Rectangulo")
    print("4. Trapecio")
    opcion = input("Seleccione figura: ").strip()

    if opcion == "1":
        area, perimetro = circulo()
    elif opcion == "2":
        area, perimetro = triangulo()
    elif opcion == "3":
        area, perimetro = rectangulo()
    elif opcion == "4":
        area, perimetro = trapecio()
    else:
        print("Opcion invalida.")
        return

    print(f"Area: {area:.2f}")
    print(f"Perimetro: {perimetro:.2f}")


if __name__ == "__main__":
    main()
