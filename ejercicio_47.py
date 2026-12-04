import math


def main():
    x1 = float(input("x1: "))
    y1 = float(input("y1: "))
    x2 = float(input("x2: "))
    y2 = float(input("y2: "))

    distancia_euclidiana = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
    distancia_manhattan = abs(x2 - x1) + abs(y2 - y1)

    print(f"Distancia Euclidiana: {distancia_euclidiana:.2f}")
    print(f"Distancia Manhattan: {distancia_manhattan:.2f}")


if __name__ == "__main__":
    main()
