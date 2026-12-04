def main():
    lineas = [
        "2026-01-01,Teclado,Tecnologia,120000",
        "2026-01-02,Silla,Muebles,250000",
        "2026-01-03,Monitor,Tecnologia,800000",
        "2026-01-04,Mesa,Muebles,450000",
        "2026-01-05,Mouse,Tecnologia,60000",
        "2026-01-06,Lampara,Hogar,90000",
        "2026-01-07,Sofa,Muebles,1200000",
        "2026-01-08,Audifonos,Tecnologia,200000",
    ]

    totales = {}
    for linea in lineas[1:] if lineas[0].startswith("Fecha") else lineas:
        partes = linea.split(",")
        if len(partes) != 4:
            continue
        categoria = partes[2]
        monto = float(partes[3])
        totales[categoria] = totales.get(categoria, 0) + monto

    print("Total de ventas por categoria:")
    for categoria, total in sorted(totales.items(), key=lambda x: x[1], reverse=True):
        print(f"  {categoria}: ${total:,.2f}")

    if totales:
        mejor = max(totales, key=totales.get)
        print(f"\nCategoria con mayores ingresos: {mejor} (${totales[mejor]:,.2f})")


if __name__ == "__main__":
    main()
