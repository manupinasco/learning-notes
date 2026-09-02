# Teoría: Estadística y Probabilidad

## 1. Intervalos de Confianza (IC)
Un intervalo de confianza nos da un rango de valores plausibles para un parámetro poblacional (como la media $\mu$), basado en los datos de una muestra.
*   **Fórmula General:** Estimador $\pm$ (Margen de Error)
*   **Para la media poblacional:** $\bar{x} \pm z \cdot \frac{\sigma}{\sqrt{n}}$
*   El **Nivel de confianza** (ej. 95%) indica que si repitiéramos el experimento 1000 veces, aproximadamente el 95% de los intervalos generados contendrían el verdadero parámetro poblacional.

## 2. Distribuciones Fundamentales
*   **Distribución Normal:** Simétrica y en forma de campana. Caracterizada por $\mu$ y $\sigma$. Muchos fenómenos convergen a esta distribución gracias al Teorema Central del Límite.
*   **Distribución Exponencial:** Modela el tiempo transcurrido entre eventos en un proceso de Poisson. Su parámetro es $\lambda$ (tasa). Esperanza = $1/\lambda$, Varianza = $1/\lambda^2$.

## 3. Error Estándar (SE)
Es la desviación estándar de la distribución muestral de un estadístico. En A/B testing (diferencia de dos medias independientes), el SE combinado se calcula asumiendo varianzas muestrales $s_1^2$ y $s_2^2$:
$$ SE = \sqrt{ \frac{s_1^2}{n_1} + \frac{s_2^2}{n_2} } $$
*(Si $n_1 = n_2 = n$, se simplifica a $\frac{\sqrt{s_1^2 + s_2^2}}{\sqrt{n}}$).*
