def main():
    try:
        distancia = float(input("Distancia en metros: "))
        tiempo = float(input("Tiempo en segundos: "))

        velocidad = distancia / tiempo
        velocidad_kmh = velocidad * 3.6

        print(f"Velocidad: {velocidad:.2f} m/s")
        print(f"Velocidad: {velocidad_kmh:.2f} km/h")
    except ValueError:
        print("Error: debe ingresar valores numericos.")
    except ZeroDivisionError:
        print("Error: el tiempo no puede ser cero.")


if __name__ == "__main__":
    main()
