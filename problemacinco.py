"""
Fundamentos de Programación (213022A_2204) - Fase 5 Evaluación Final POA
Problema 5: Horas semanales trabajadas y clasificación de la jornada laboral

El programa registra en una matriz las horas trabajadas por 4 recursos durante
la semana, calcula el total semanal de cada uno y clasifica su jornada.
"""

# Constante de la regla: umbral de horas semanales
UMBRAL_HORAS = 40

# Matriz de datos: [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
equipo = [
    ["Ana Torres",    9, 9, 8, 9, 8],
    ["Carlos Gómez",  8, 8, 8, 8, 8],
    ["Laura Pérez",   7, 8, 6, 8, 7],
    ["Andrés Ruiz",  10, 9, 10, 8, 9],
]


def analizar_jornada(registro):
    """
    Recibe la fila de un recurso: [nombre, lunes, martes, miércoles, jueves, viernes].
    Calcula el total de horas semanales y clasifica la jornada.
    Retorna: (total_horas, clasificacion)
    """
    total_horas = 0

    for i in range(1, len(registro)):
        total_horas = total_horas + registro[i]

    # Lógica de negocio: más de 40 horas es sobretiempo
    if total_horas > UMBRAL_HORAS:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total_horas, clasificacion


def mostrar_resultados(matriz):
    """Recorre la matriz y muestra nombre, total de horas y clasificación."""
    print("=" * 56)
    print(f"{'RECURSO':<18}{'TOTAL HORAS':>12}   {'CLASIFICACIÓN'}")
    print("=" * 56)

    for fila in matriz:
        nombre = fila[0]
        total, clasificacion = analizar_jornada(fila)
        print(f"{nombre:<18}{total:>12}   {clasificacion}")

    print("=" * 56)


# Programa principal
mostrar_resultados(equipo)