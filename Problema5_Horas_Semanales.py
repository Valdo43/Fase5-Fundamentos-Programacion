# UNIVERSIDAD NACIONAL ABIERTA Y A DISTANCIA - UNAD
# Curso: Fundamentos de Programacion
# Codigo: 213022
# Fase 5 - Evaluacion Final POA
# Problema 5: Matriz de horas trabajadas por recurso

# Cada fila contiene: nombre, lunes, martes, miercoles, jueves y viernes.
recursos = [
    ["Carlos", 8, 8, 8, 8, 10],
    ["Maria", 8, 8, 8, 8, 8],
    ["Pedro", 9, 9, 9, 9, 8],
    ["Ana", 7, 8, 8, 7, 8]
]


def calcular_jornada(matriz):
    """Calcula las horas semanales y clasifica la jornada de cada recurso."""
    print("\n===== REPORTE DE HORAS SEMANALES =====")
    print("-" * 65)
    print(f"{'Recurso':<15}{'Total de horas':<20}{'Clasificacion'}")
    print("-" * 65)

    for recurso in matriz:
        nombre = recurso[0]
        total_horas = sum(recurso[1:6])

        if total_horas > 40:
            clasificacion = "Sobretiempo"
        else:
            clasificacion = "Horario estandar"

        print(f"{nombre:<15}{total_horas:<20}{clasificacion}")

    print("-" * 65)


def main():
    calcular_jornada(recursos)


if __name__ == "__main__":
    main()
