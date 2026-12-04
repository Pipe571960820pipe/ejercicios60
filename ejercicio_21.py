def main():
    lineas = [
        "192.168.1.10 GET /index 200",
        "192.168.1.11 POST /login 200",
        "10.0.0.5 GET /admin 403",
        "192.168.1.10 GET /datos 500",
        "10.0.0.5 GET /noexiste 404",
        "172.16.0.2 GET /home 200",
        "10.0.0.5 POST /api 500",
        "192.168.1.11 GET /perfil 200",
        "172.16.0.2 GET /privado 401",
        "10.0.0.5 GET /x 404",
        "192.168.1.10 GET /y 200",
        "172.16.0.2 GET /z 500",
    ]

    total = 0
    exitosas = 0
    errores_por_ip = {}

    for linea in lineas:
        partes = linea.split()
        if len(partes) < 4:
            continue
        ip = partes[0]
        codigo = int(partes[-1])
        total += 1
        if codigo == 200:
            exitosas += 1
        elif 400 <= codigo < 600:
            errores_por_ip[ip] = errores_por_ip.get(ip, 0) + 1

    porcentaje = (exitosas / total * 100) if total else 0

    top_errores = sorted(errores_por_ip.items(), key=lambda x: x[1], reverse=True)[:3]

    resumen = []
    resumen.append("RESUMEN DE LOG DEL SERVIDOR")
    resumen.append(f"Total de peticiones: {total}")
    resumen.append(f"Respuestas exitosas (200): {exitosas} ({porcentaje:.2f}%)")
    resumen.append("Top 3 IPs con mas errores (4xx/5xx):")
    for ip, cantidad in top_errores:
        resumen.append(f"  {ip}: {cantidad} errores")

    texto = "\n".join(resumen)
    print(texto)

    with open("resumen_log.txt", "w", encoding="utf-8") as archivo:
        archivo.write(texto + "\n")
    print("\nResumen exportado a resumen_log.txt")


if __name__ == "__main__":
    main()
