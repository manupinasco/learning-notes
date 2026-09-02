# Teoría: Métodos Numéricos

El análisis numérico nos permite encontrar soluciones aproximadas a problemas matemáticos complejos (como encontrar las raíces de una función no lineal) donde las soluciones analíticas son imposibles o muy costosas.

## 1. Método de Newton-Raphson
Es un método iterativo abierto que utiliza la derivada de la función para encontrar la raíz. 
*   **Fórmula:** $x_{n+1} = x_n - f(x_n)/f'(x_n)$
*   **Convergencia:** Cuadrática (el orden de convergencia es 2 cerca de la raíz simple).
*   **Desventajas:** Requiere conocer la derivada analítica de la función. Falla si $f'(x) = 0$.

## 2. Método de la Secante
Una variación del método de Newton que aproxima la derivada utilizando la tasa de cambio entre dos puntos anteriores.
*   **Fórmula:** $x_{n+1} = x_n - f(x_n) \frac{x_n - x_{n-1}}{f(x_n) - f(x_{n-1})}$
*   **Convergencia:** Superlineal (orden de convergencia aprox 1.618).
*   **Ventajas:** No requiere calcular derivadas.

## 3. Método de Bisección
Es un método cerrado basado en el Teorema del Valor Intermedio. Requiere un intervalo $[a, b]$ tal que $f(a) \cdot f(b) < 0$.
*   **Proceso:** Se divide el intervalo a la mitad iterativamente.
*   **Convergencia:** Lineal y lenta, pero **garantizada** siempre que la función sea continua en el intervalo.

## 4. Iteración de Punto Fijo
Resuelve ecuaciones de la forma $x = g(x)$. Se usa frecuentemente para analizar sistemas dinámicos o componer funciones de forma iterativa.
