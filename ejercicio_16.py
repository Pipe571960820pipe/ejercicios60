def main():
    cola = []
    contador = 0

    while True:
        print(f"\nPersonas en espera: {len(cola)}")
        print("1. Tomar turno")
        print("2. Atender turno")
        print("3. Ver cola de espera")
        print("4. Salir")
        opcion = input("Opcion: ").strip()

        if opcion == "1":
            contador += 1
            turno = f"T-{contador:03d}"
            cola.append(turno)
            print(f"Turno asignado: {turno}")
        elif opcion == "2":
            if cola:
                atendido = cola.pop(0)
                print(f"Atendiendo turno {atendido}")
            else:
                print("No hay turnos en espera.")
        elif opcion == "3":
            if cola:
                print("Cola de espera:", ", ".join(cola))
            else:
                print("La cola esta vacia.")
        elif opcion == "4":
            print("Saliendo del sistema.")
            break
        else:
            print("Opcion invalida.")


if __name__ == "__main__":
    main()
