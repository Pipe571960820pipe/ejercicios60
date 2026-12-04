def main():
    salario = float(input("Salario mensual: "))
    endeudamiento = float(input("Nivel de endeudamiento (% de ingresos): "))
    antecedentes = input("Antecedentes crediticios positivos? (s/n): ").lower() == "s"
    edad = int(input("Edad: "))

    if salario < 0 or endeudamiento < 0 or edad < 0:
        print("Error: datos invalidos.")
        return

    puntos_salario = 30 if salario > 4000000 else 0
    puntos_endeudamiento = 30 if endeudamiento < 30 else 0
    puntos_antecedentes = 25 if antecedentes else 0
    puntos_edad = 15 if edad > 25 else 0

    total = puntos_salario + puntos_endeudamiento + puntos_antecedentes + puntos_edad

    if total > 80:
        clasificacion = "Aprobado"
    elif total >= 50:
        clasificacion = "Revision manual"
    else:
        clasificacion = "Rechazado"

    print("\nDesglose de puntaje:")
    print(f"  Salario alto:              {puntos_salario} pts")
    print(f"  Endeudamiento bajo:        {puntos_endeudamiento} pts")
    print(f"  Experiencia positiva:      {puntos_antecedentes} pts")
    print(f"  Edad mayor a 25:           {puntos_edad} pts")
    print(f"  Puntaje total:             {total} / 100")
    print(f"Clasificacion: {clasificacion}")


if __name__ == "__main__":
    main()
