# Entregable: Python Desde Cero (Niveles 1-7)

Este repositorio contiene la solución completa a los retos de programación propuestos en el taller "Python Desde Cero". El proyecto está dividido en scripts independientes que demuestran el dominio progresivo de los fundamentos del lenguaje, incluyendo el manejo de variables, la conversión de tipos, el uso de f-strings para formateo avanzado, el control de flujo con estructuras condicionales (if/elif/else y match-case) y la correcta aplicación de los operadores lógicos y matemáticos.

El archivo principal de la entrega es `nivel_07_boletin.py`, el cual integra todos los conceptos en un sistema de evaluación de calificaciones que interactúa con el usuario, procesa los datos y devuelve retroalimentación personalizada.

## Manual de Depuración (Reto Nivel 7)

Como parte de los entregables del jefe final, a continuación se documenta la inyección intencional de tres tipos de errores distintos en el código, detallando la experiencia de diagnóstico y las estrategias utilizadas para solucionarlos, consolidando así una metodología de resolución de problemas.

### 1. Error de Sintaxis (SyntaxError)
**Qué error salió:** Al eliminar intencionalmente los dos puntos (`:`) al final de la instrucción `if promedio >= 4.5` en el script del boletín, el intérprete de Python se detuvo inmediatamente antes de ejecutar el programa, arrojando el mensaje `SyntaxError: expected ':'`.
**Cómo se detectó:** El error fue reportado directamente por la consola en el traceback, señalando con una flecha el lugar exacto (la línea y la columna) donde el lenguaje esperaba encontrar el carácter de apertura de bloque. Al ser un error de sintaxis, el programa ni siquiera logró arrancar.
**Cómo se arregló:** Se restituyeron los dos puntos al final de la condición. Esto reafirma que en Python, estructuras como `if`, `elif`, `else` y `match` exigen estrictamente este símbolo para indicarle al intérprete que las siguientes líneas indentadas pertenecen a ese bloque lógico.

### 2. Error en Tiempo de Ejecución (ValueError / TypeError)
**Qué error salió:** Durante la ejecución normal del programa, cuando la consola solicitó ingresar la primera nota matemática, se digitó intencionalmente la palabra "cuatro" en lugar del número `4.0`. Esto provocó un cierre abrupto del programa con el mensaje `ValueError: could not convert string to float: 'cuatro'`.
**Cómo se detectó:** A diferencia del error de sintaxis, el programa inició correctamente y funcionó hasta llegar a la línea de captura de datos. Al intentar procesar la entrada, el traceback en la consola indicó que el fallo ocurrió en la línea específica donde se aplicaba la función `float(input())`.
**Cómo se arregló:** El error radica en que la función `float()` requiere caracteres numéricos válidos para realizar el *casting*. La solución técnica inmediata consiste en ingresar el dato en el formato correcto numérico. A nivel de código, para evitar que el programa colapse en el futuro, se podría implementar un bloque `try/except` (fuera del alcance de los niveles actuales) que atrape la excepción y le pida amablemente al usuario que vuelva a digitar el número.

### 3. Error Lógico (Precedencia de Operadores)
**Qué error salió:** Se alteró intencionalmente la fórmula matemática para calcular el promedio de las tres notas, escribiendo `promedio = n1 + n2 + n3 / 3` (sin paréntesis). Al ingresar tres notas de `5.0`, el programa no arrojó ninguna alerta ni mensaje en rojo en la consola, pero determinó que el promedio del estudiante era `11.66`.
**Cómo se detectó:** Este es el tipo de error más peligroso porque el compilador asume que la instrucción es válida. Se detectó aplicando una prueba de escritorio rigurosa: calculando manualmente el resultado esperado con datos predecibles (tres notas máximas deben dar un promedio máximo de 5.0) y comparándolo con la salida anómala del sistema.
**Cómo se arregló:** Se aplicaron conocimientos sobre la precedencia de operadores matemáticos. Python, al igual que las calculadoras estándar, procesa la división antes que la suma. Al encerrar las sumas entre paréntesis `(n1 + n2 + n3) / 3`, se forzó al intérprete a sumar primero la totalidad de las calificaciones y, finalmente, dividir ese bloque entre tres, restaurando la integridad de los resultados.
