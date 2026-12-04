def main():
    preguntas = [
        ("Tiene fiebre alta?", 30),
        ("Tiene dificultad para respirar?", 30),
        ("Tiene dolor en el pecho?", 25),
        ("Los sintomas llevan mas de 3 dias?", 10),
        ("Tiene antecedentes medicos de riesgo?", 15),
    ]

    puntaje = 0
    print("Cuestionario de triaje:")
    for pregunta, peso in preguntas:
        respuesta = input(f"{pregunta} (s/n): ").strip().lower()
        if respuesta == "s":
            puntaje += peso

    if puntaje >= 70:
        nivel = "Nivel 1 - Urgencia Vital (Rojo)"
    elif puntaje >= 40:
        nivel = "Nivel 2 - Urgencia Alta (Naranja)"
    else:
        nivel = "Nivel 3 - Consulta General (Verde)"

    print(f"\nPuntaje de riesgo: {puntaje}")
    print(f"Clasificacion: {nivel}")


if __name__ == "__main__":
    main()
