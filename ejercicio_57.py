def main():
    entrada = input("Votos separados por espacio (1-4, otro = nulo): ")
    votos = [int(x) for x in entrada.split()]

    if not votos:
        print("No se registraron votos.")
        return

    conteo = {1: 0, 2: 0, 3: 0, 4: 0}
    nulos = 0
    for voto in votos:
        if voto in conteo:
            conteo[voto] += 1
        else:
            nulos += 1

    validos = sum(conteo.values())

    print(f"Total de votos: {len(votos)}")
    print(f"Votos validos: {validos}")
    print(f"Votos nulos: {nulos}")

    if validos == 0:
        print("No hay votos validos.")
        return

    print("\nResultados:")
    for candidato in range(1, 5):
        porcentaje = conteo[candidato] / validos * 100
        print(f"  Candidato {candidato}: {conteo[candidato]} votos ({porcentaje:.2f}%)")

    ordenados = sorted(conteo.items(), key=lambda x: x[1], reverse=True)
    primero, votos_primero = ordenados[0]

    if votos_primero / validos > 0.5:
        print(f"\nGanador con mayoria absoluta: Candidato {primero}")
    else:
        segundo = ordenados[1][0]
        print(f"\nSegunda vuelta entre Candidato {primero} y Candidato {segundo}")


if __name__ == "__main__":
    main()
