import random


def main():
    secreto = random.randint(1, 100)
    intentos = 0
    maximo = 7

    while intentos < maximo:
        intento = int(input(f"Intento {intentos + 1}/{maximo}: "))
        intentos += 1

        if intento == secreto:
            print(f"Felicitaciones! Adivinaste en {intentos} intentos.")
            return
        if intento < secreto:
            print("El numero oculto es Mayor.")
        else:
            print("El numero oculto es Menor.")

    print(f"Se agotaron los intentos. El numero secreto era {secreto}.")


if __name__ == "__main__":
    main()
