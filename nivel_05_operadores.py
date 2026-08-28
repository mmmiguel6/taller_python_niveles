# MISIÓN: LA CALCULADORA TOTAL - NIVEL 5

# 1. Las 7 operaciones aritméticas alineadas
print("--- Operaciones Aritméticas ---")
num1 = float(input("Ingresa el primer número: "))
num2 = float(input("Ingresa el segundo número: "))

print(f"|{'Suma':<20}| {num1 + num2:>8.2f}|")
print(f"|{'Resta':<20}| {num1 - num2:>8.2f}|")
print(f"|{'Multiplicación':<20}| {num1 * num2:>8.2f}|")
print(f"|{'División':<20}| {num1 / num2:>8.2f}|")
print(f"|{'División entera':<20}| {num1 // num2:>8.0f}|")
print(f"|{'Residuo (módulo)':<20}| {num1 % num2:>8.2f}|")
print(f"|{'Potencia':<20}| {num1 ** num2:>8.2f}|")

# 2. Detector de características numéricas
print("\n--- Detector de Números ---")
numero = int(input("Ingresa un número entero: "))
print(f"¿Es par? {numero % 2 == 0}")
print(f"¿Es múltiplo de 3? {numero % 3 == 0}")
print(f"¿Está entre 1 y 100? {1 <= numero <= 100}")

# 3. Filtro de tienda (una sola expresión lógica)
print("\n--- Filtro de Tienda ---")
precio = 150000
talla = "M"
color = "negro"
hay_stock = True

# Se evalúa si el producto cumple con los requisitos simultáneamente
cumple_filtro = (50000 <= precio <= 200000) and (talla == "M") and (color == "negro" or color == "blanco") and hay_stock
print(f"¿El producto cumple con el filtro buscado? {cumple_filtro}")

# 4. Reto nivel jefe: Explicación de precedencia
# 10 / 2  -> Evalúa a 5.0 porque la división estándar siempre produce un float.
# 10 // 3 -> Evalúa a 3 porque la división entera recorta la parte decimal.
# 2 ** 3 ** 2 -> Evalúa a 512 porque las potencias se procesan de derecha a izquierda (3**2 es 9, y luego 2**9 es 512).