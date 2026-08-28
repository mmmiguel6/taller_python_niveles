# MISIÓN: PROGRAMA CONVERSADOR - NIVEL 4

# 1. Calculadora de promedio
print("--- Calculadora de Promedio ---")
nota1 = float(input("Ingresa la primera nota (ej. 4.5): "))
nota2 = float(input("Ingresa la segunda nota (ej. 3.8): "))
nota3 = float(input("Ingresa la tercera nota (ej. 4.2): "))
promedio = (nota1 + nota2 + nota3) / 3
print(f"El promedio final es: {promedio:.2f}")

# 2. Ficha de perfil interactiva
print("\n--- Ficha de Perfil ---")
nombre = input("¿Cuál es tu nombre? ")
edad = int(input("¿Cuántos años tienes? "))
ciudad = input("¿De qué ciudad eres? ")
# Se realiza una operación matemática directamente dentro de la f-string
print(f"Hola {nombre} de {ciudad}. Tienes {edad} años, lo que significa que cumplirás 30 años en {2026 + (30 - edad)}.")

# 3. Explicación de errores (ValueError)
# Si el usuario escribe "hola" al pedir una nota: ValueError: could not convert string to float: 'hola'.
# Explicación: float() solo puede transformar caracteres numéricos, no palabras.
# Si el usuario escribe "4,5" al pedir una nota: ValueError: could not convert string to float: '4,5'.
# Explicación: Python exige el punto (.) como separador decimal. La coma rompe la conversión.

# 4. Reto nivel jefe: Tabla alineada con anchos fijos
print("\n--- Tabla de Estudiantes ---")
print(f"|{'Nombre':<15}|{'Nota':>6}|")
print("-" * 24)
print(f"|{'Miguel':<15}|{4.80:>6.2f}|")
print(f"|{'Ana':<15}|{3.50:>6.2f}|")
print(f"|{'Sebastián':<15}|{4.20:>6.2f}|")