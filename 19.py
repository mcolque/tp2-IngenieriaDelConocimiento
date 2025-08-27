def calcular_goles_totales(resultados):
    
    goles_anotados = 0
    goles_recibidos = 0

    for equipo in resultados:
        anotados, recibidos = resultados[equipo]
        goles_anotados = goles_anotados + anotados
        goles_recibidos = goles_recibidos + recibidos

    return goles_anotados, goles_recibidos



resultados = {
    "Equipo A": (3, 2),
    "Equipo B": (1, 1),
    "Equipo C": (4, 0)
}

anotados, recibidos = calcular_goles_totales(resultados)

print("Total de goles anotados:", anotados)
print("Total de goles recibidos:", recibidos)