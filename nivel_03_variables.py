# MISIÓN: TU FICHA DE PERSONAJE - NIVEL 3

# 1. Creación de variables y comprobación de tipos
nombre_completo = "Miguel Ángel"
edad_actual = 20
estatura_metros = 1.75
tiene_mascota = True
videojuego_favorito = "Zelda"
horas_de_sueno = 7.5

print(nombre_completo, edad_actual, estatura_metros, tiene_mascota, videojuego_favorito, horas_de_sueno)
print(type(nombre_completo), type(edad_actual), type(estatura_metros), type(tiene_mascota))

# 2. Nombres malos vs buenos (Explicación de legibilidad)
# MALO: n = "Miguel" -> BUENO: nombre_completo = "Miguel" (Es descriptivo y no deja lugar a dudas)
# MALO: e = 20 -> BUENO: edad_actual = 20 (Evita ambigüedades con otras variables numéricas)
# MALO: h = 7.5 -> BUENO: horas_sueno_diarias = 7.5 (Indica claramente qué representa el número flotante)

# 3. Provocar y solucionar el TypeError
# Descomentar la siguiente línea provoca TypeError: unsupported operand type(s) for +: 'int' and 'str'
# Porque Python tiene tipado fuerte y se niega a sumar matemáticamente un número con un texto.
# print(edad_actual + " años")

# Solución A: Usando la separación por comas en print()
print("Tengo", edad_actual, "años")

# Solución B: Usando casting explícito con str()
print("Tengo " + str(edad_actual) + " años")