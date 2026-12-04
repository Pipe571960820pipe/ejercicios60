def calcular_factura(monto, tipo, articulos):
    tipo = tipo.strip().lower()
    descuento = 0.0
    if tipo == "vip" and monto > 500000:
        descuento = 0.15
    elif tipo == "corporativo":
        descuento = 0.10
        if articulos > 20:
            descuento += 0.05
    elif tipo == "regular" and monto > 300000:
        descuento = 0.05

    valor_descuento = monto * descuento
    subtotal = monto - valor_descuento
    iva = subtotal * 0.19
    total = subtotal + iva
    return valor_descuento, subtotal, iva, total

def main():
    monto = float(input("Monto bruto de la compra: "))
    tipo = input("Tipo de cliente (Regular/VIP/Corporativo): ")
    articulos = int(input("Cantidad de articulos: "))

    if monto < 0 or articulos < 0:
        print("Error: no se permiten valores negativos.")
        return

    descuento, subtotal, iva, total = calcular_factura(monto, tipo, articulos)
    print(f"Monto bruto:  ${monto:,.2f}")
    print(f"Descuento:    ${descuento:,.2f}")
    print(f"Subtotal:     ${subtotal:,.2f}")
    print(f"IVA (19%):    ${iva:,.2f}")
    print(f"Total final:  ${total:,.2f}")

if __name__ == "__main__":
    main()
