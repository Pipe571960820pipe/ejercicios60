def main():
    catalogo = {
        "P01": {"nombre": "Cafe", "precio": 5000},
        "P02": {"nombre": "Pan", "precio": 2000},
        "P03": {"nombre": "Leche", "precio": 3500},
        "P04": {"nombre": "Arroz", "precio": 4200},
    }
    carrito = {}

    while True:
        print("\n1. Agregar articulo")
        print("2. Eliminar articulo")
        print("3. Ver carrito")
        print("4. Generar recibo")
        print("5. Salir")
        opcion = input("Opcion: ").strip()

        if opcion == "1":
            codigo = input("Codigo: ").strip().upper()
            if codigo not in catalogo:
                print("Producto no encontrado.")
                continue
            cantidad = int(input("Cantidad: "))
            if cantidad <= 0:
                print("Cantidad invalida.")
                continue
            carrito[codigo] = carrito.get(codigo, 0) + cantidad
            print("Articulo agregado.")
        elif opcion == "2":
            codigo = input("Codigo a eliminar: ").strip().upper()
            if codigo in carrito:
                del carrito[codigo]
                print("Articulo eliminado.")
            else:
                print("El articulo no esta en el carrito.")
        elif opcion == "3":
            if not carrito:
                print("Carrito vacio.")
            for codigo, cantidad in carrito.items():
                nombre = catalogo[codigo]["nombre"]
                precio = catalogo[codigo]["precio"]
                print(f"  {codigo} {nombre} x{cantidad} = ${precio * cantidad:,.2f}")
        elif opcion == "4":
            subtotal = 0
            print("\nRECIBO")
            for codigo, cantidad in carrito.items():
                nombre = catalogo[codigo]["nombre"]
                precio = catalogo[codigo]["precio"]
                valor = precio * cantidad
                subtotal += valor
                print(f"  {nombre} x{cantidad}: ${valor:,.2f}")
            iva = subtotal * 0.19
            total = subtotal + iva
            print(f"Subtotal: ${subtotal:,.2f}")
            print(f"IVA (19%): ${iva:,.2f}")
            print(f"Total: ${total:,.2f}")
        elif opcion == "5":
            break
        else:
            print("Opcion invalida.")


if __name__ == "__main__":
    main()
