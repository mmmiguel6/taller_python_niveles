# MISIÓN: EL PROGRAMA QUE ELIGE - NIVEL 6

# 1. Clasificador de edades
print("--- Clasificador de Edades ---")
edad_persona = int(input("Ingresa una edad: "))

if edad_persona >= 65:
    print("Clasificación: Adulto mayor")
elif edad_persona >= 18:
    print("Clasificación: Adulto")
elif edad_persona >= 12:
    print("Clasificación: Adolescente")
elif edad_persona >= 0:
    print("Clasificación: Niño")
else:
    print("Edad inválida (número negativo).")

# 2. Operador ternario para clima
print("\n--- Evaluador de Temperatura ---")
temperatura = float(input("Ingresa la temperatura actual: "))

# Decisión compacta en una sola línea integrada en una f-string
print(f"El clima de hoy: {'Hace calor' if temperatura > 25 else 'Está fresco'}.")

# 3. Menú interactivo con match-case
print("\n--- Menú Principal ---")
print("1. Consultar nota")
print("2. Ver promedio")
print("3. Ayuda")
print("4. Salir")
opcion_menu = input("Elige una opción (1-4): ")

match opcion_menu:
    case "1":
        print("Tu nota en la última evaluación es 4.5.")
    case "2":
        print("Tu promedio acumulado es 4.2.")
    case "3":
        print("Contactando al servicio de soporte técnico...")
    case "4":
        print("Cerrando la sesión. ¡Hasta luego!")
    case _:
        print("Opción inválida. El comodín (_) atrapó un valor no esperado.")

# 4. Reto nivel jefe: Corrección del bug del orden en elif
# ERROR ORIGINAL:
# if nota >= 3.0: 
#    print("Aprobaste")
# elif nota >= 4.5: 
#    print("¡Excelente!")
# REGLA VIOLADA: El flujo if/elif se detiene en la PRIMERA condición que resulta verdadera. 
# Si se pone primero >= 3.0, una nota de 5.0 entra ahí y jamás llega a evaluarse como "Excelente".

print("\n--- Corrección del Bug de Notas ---")
nota_prueba = 5.0
if nota_prueba >= 4.5:
    print("¡Excelente! - El flujo entra correctamente aquí primero.")
elif nota_prueba >= 3.0:
    print("Aprobaste")
else:
    print("Reprobaste")