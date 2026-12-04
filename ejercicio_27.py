def main():
    dias = ["Lun", "Mar", "Mie", "Jue", "Vie", "Sab", "Dom"]
    ciudades = []
    matriz = []

    for i in range(4):
        nombre = input(f"Nombre de la ciudad {i + 1}: ")
        ciudades.append(nombre)
        fila = []
        for j in range(7):
            fila.append(float(input(f"  Temperatura {nombre} {dias[j]}: ")))
        matriz.append(fila)

    promedios = []
    for i in range(4):
        promedios.append(sum(matriz[i]) / 7)

    maxima = matriz[0][0]
    ciudad_max = 0
    dia_max = 0
    for i in range(4):
        for j in range(7):
            if matriz[i][j] > maxima:
                maxima = matriz[i][j]
                ciudad_max = i
                dia_max = j

    indice_min = promedios.index(min(promedios))

    print("\nMatriz de temperaturas:")
    print("Ciudad".ljust(12) + "".join(d.rjust(7) for d in dias))
    for i in range(4):
        print(ciudades[i].ljust(12) + "".join(f"{v:7.1f}" for v in matriz[i]))

    print("\nPromedio semanal por ciudad:")
    for i in range(4):
        print(f"  {ciudades[i]}: {promedios[i]:.2f}")

    print(f"\nTemperatura mas alta: {maxima:.1f} en {ciudades[ciudad_max]} el {dias[dia_max]}")
    print(f"Ciudad con promedio mas bajo: {ciudades[indice_min]} ({promedios[indice_min]:.2f})")


if __name__ == "__main__":
    main()
