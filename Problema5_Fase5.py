# -*- coding: utf-8 -*-
"""
UNAD - Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA
Problema 5: Control de horas trabajadas por recurso

Estudiante: Cristian Camilo Barrera Martínez

Descripción:
    Una matriz registra las horas trabajadas por un equipo durante la
    semana con el formato:
        [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
    El programa calcula el total de horas semanales de cada recurso y
    clasifica su jornada laboral:
        - Total > 40 horas  -> "Sobretiempo"
        - Total <= 40 horas -> "Horario estándar"
"""

# ----------------------------------------------------------------------
# CONSTANTES
# ----------------------------------------------------------------------
UMBRAL_HORAS = 40            # Límite semanal de la jornada estándar
CLASIF_SOBRETIEMPO = "Sobretiempo"
CLASIF_ESTANDAR = "Horario estándar"


# ----------------------------------------------------------------------
# DATOS INICIALES: matriz con 4 recursos
# Formato por fila: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
# ----------------------------------------------------------------------
matriz_horas = [
    ["Ana Torres",    8,  9,  8,  9,  8],   # 42 h -> Sobretiempo
    ["Carlos Pérez",  8,  8,  8,  8,  8],   # 40 h -> Horario estándar (límite)
    ["Laura Gómez",   7,  8,  6,  8,  7],   # 36 h -> Horario estándar
    ["Miguel Rojas", 10,  9, 10,  8,  9],   # 46 h -> Sobretiempo
]


# ----------------------------------------------------------------------
# MÓDULO (FUNCIÓN) PRINCIPAL
# ----------------------------------------------------------------------
def calcular_jornada(horas_diarias):
    """
    Recibe la lista de horas trabajadas de lunes a viernes por un recurso.
    Calcula la suma total de horas semanales y clasifica la jornada.

    Parámetro:
        horas_diarias (list): horas de cada día (valores numéricos >= 0).

    Retorna:
        tuple: (total_horas, clasificacion)
    """
    total = 0
    for horas in horas_diarias:          # Estructura repetitiva
        total = total + horas            # Acumulador

    if total > UMBRAL_HORAS:             # Estructura condicional
        clasificacion = CLASIF_SOBRETIEMPO
    else:
        clasificacion = CLASIF_ESTANDAR

    return total, clasificacion


# ----------------------------------------------------------------------
# MÓDULO (PROCEDIMIENTO) DE SALIDA
# ----------------------------------------------------------------------
def mostrar_informe(matriz):
    """Recorre la matriz y muestra el informe de horas por recurso."""
    ancho = 56
    print("=" * ancho)
    print("   INFORME DE HORAS SEMANALES POR RECURSO")
    print("=" * ancho)
    print(f"{'Recurso':<18}{'Total horas':>12}   {'Clasificación':<20}")
    print("-" * ancho)

    for fila in matriz:                  # Recorre cada recurso (fila)
        nombre = fila[0]
        horas_diarias = fila[1:]         # Lunes a Viernes
        total, clasificacion = calcular_jornada(horas_diarias)
        print(f"{nombre:<18}{total:>12}   {clasificacion:<20}")

    print("=" * ancho)
    print(f"Umbral de jornada estándar: {UMBRAL_HORAS} horas semanales")


# ----------------------------------------------------------------------
# PROGRAMA PRINCIPAL
# ----------------------------------------------------------------------
def main():
    mostrar_informe(matriz_horas)


if __name__ == "__main__":
    main()