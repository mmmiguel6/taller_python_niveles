# ===== BOLETÍN INTELIGENTE DE CALIFICACIONES =====
# Proyecto Integrador - Nivel 7 (Python Desde Cero)

NOTA_MINIMA = 3.0  # Constante de aprobación

print("=" * 36)
print("   BOLETÍN DE CALIFICACIONES")
print("=" * 36)

# Entrada de datos con conversión explícita
nombre = input("Nombre del estudiante: ")
n1 = float(input("Nota 1: "))
n2 = float(input("Nota 2: "))
n3 = float(input("Nota 3: "))

# Cálculos aritméticos y estadísticas
promedio = (n1 + n2 + n3) / 3
mejor_nota = max(n1, n2, n3)
aprobo = promedio >= NOTA_MINIMA

# Operador ternario para definición de estado
estado = "APROBADO" if aprobo else "REPROBADO"

# Reporte de resultados formateado con f-strings
print(f"\nEstudiante: {nombre.title()}")
print(f"Promedio: {promedio:.2f}")
print(f"Mejor nota: {mejor_nota:.1f}")
print(f"Estado: {estado}")

# Cadena de decisiones encadenadas (evaluación en orden de rigor)
if promedio >= 4.5:
    print("Desempeño: SUPERIOR")
elif promedio >= 4.0:
    print("Desempeño: ALTO")
elif promedio >= NOTA_MINIMA:
    print("Desempeño: BÁSICO")
else:
    print("Desempeño: BAJO")

# Menú interactivo mediante estructura match-case (Python 3.10+)
print("\n¿Qué quieres hacer? (repasar / mejorar / salir)")
accion = input("> ").lower().strip()

match accion:
    case "repasar":
        print("Empieza por repasar los conceptos de la materia con tu nota más baja.")
    case "mejorar":
        # Resolución del caso borde: validación antes de calcular puntos faltantes
        if promedio >= 4.0:
            print("¡Felicitaciones! Ya alcanzaste o superaste la meta de desempeño ALTO (4.0).")
        else:
            falta = (4.0 * 3) - (n1 + n2 + n3)
            print(f"Para alcanzar un promedio de 4.0 te faltan {falta:.2f} puntos en total.")
    case "salir":
        print("¡Hasta la próxima! Sesión finalizada.")
    case _:
        print("Opción no válida. Por favor elige entre repasar, mejorar o salir.")