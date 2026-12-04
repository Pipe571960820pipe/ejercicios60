def es_bisiesto(anio):
    return (anio % 4 == 0 and anio % 100 != 0) or (anio % 400 == 0)


def dias_del_mes(mes, anio):
    dias = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if mes == 2 and es_bisiesto(anio):
        return 29
    return dias[mes - 1]


def fecha_valida(dia, mes, anio):
    if anio < 1 or mes < 1 or mes > 12 or dia < 1:
        return False
    return dia <= dias_del_mes(mes, anio)


def dias_desde_anio_uno(dia, mes, anio):
    total = 0
    for a in range(1, anio):
        total += 366 if es_bisiesto(a) else 365
    for m in range(1, mes):
        total += dias_del_mes(m, anio)
    return total + dia


def main():
    print("Primera fecha")
    d1 = int(input("Dia: "))
    m1 = int(input("Mes: "))
    a1 = int(input("Anio: "))

    print("Segunda fecha")
    d2 = int(input("Dia: "))
    m2 = int(input("Mes: "))
    a2 = int(input("Anio: "))

    if not fecha_valida(d1, m1, a1) or not fecha_valida(d2, m2, a2):
        print("Error: alguna de las fechas no es valida.")
        return

    dias1 = dias_desde_anio_uno(d1, m1, a1)
    dias2 = dias_desde_anio_uno(d2, m2, a2)
    diferencia = abs(dias2 - dias1)

    print(f"Dias transcurridos entre las fechas: {diferencia}")


if __name__ == "__main__":
    main()
