def es_bisiesto(anio):
    return (anio % 4 == 0 and anio % 100 != 0) or (anio % 400 == 0)


def main():
    mes = int(input("Numero de mes (1-12): "))
    anio = int(input("Anio: "))

    if anio < 1:
        print("Error: anio invalido.")
        return
    if mes < 1 or mes > 12:
        print("Error: mes invalido.")
        return

    dias = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    cantidad = 29 if mes == 2 and es_bisiesto(anio) else dias[mes - 1]

    print(f"El mes {mes} del anio {anio} tiene {cantidad} dias.")
    if es_bisiesto(anio):
        print(f"El anio {anio} es bisiesto.")


if __name__ == "__main__":
    main()
