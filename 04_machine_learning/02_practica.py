# Práctica: Machine Learning & Análisis de Datos

#Estos ejercicios sirven para bajar a tierra los conceptos teóricos de regularización, métricas de clasificación, manejo de valores nulos y algoritmos base como KNN.

## 1. Ejercicio de Regularización (L1 vs L2)
#3Implementación comparativa usando `scikit-learn` para observar cómo Lasso anula coeficientes y Ridge los contrae.

import numpy as np
import pandas as pd
from sklearn.linear_model import Ridge, Lasso, LinearRegression
from sklearn.datasets import make_regression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

# Generamos datos sintéticos con variables irrelevantes
X, y, coeficientes_reales = make_regression(n_samples=200, n_features=10, n_informative=3, noise=15, coef=True, random_state=42)

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)
X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.2, random_state=42)

# Modelos
ols = LinearRegression().fit(X_train, y_train)
ridge = Ridge(alpha=10.0).fit(X_train, y_train) # Alpha es lambda
lasso = Lasso(alpha=5.0).fit(X_train, y_train)

# Comparación de coeficientes
df_coefs = pd.DataFrame({
    'Real': coeficientes_reales,
    'OLS': ols.coef_,
    'Ridge (L2)': ridge.coef_,
    'Lasso (L1)': lasso.coef_
})

print(df_coefs.round(2))


## 2. Ejercicio de Imputación de Nulos (MCAR vs MNAR)
#Simulación manual de imputación usando KNN-Imputer vs Media.

from sklearn.impute import KNNImputer, SimpleImputer
import matplotlib.pyplot as plt

# Dataset de juguete
df = pd.DataFrame({
    'edad': [25, 30, 35, np.nan, 40, 45, 50, np.nan, 22, 28],
    'salario': [50000, 60000, 65000, 75000, 80000, 85000, 90000, 40000, 45000, 55000]
})
# (La resolución completa implicaría instanciar el KNNImputer y comparar varianzas)


## 3. Implementación KNN desde cero (Distancia Euclidiana)
#Para entender cómo funciona el algoritmo antes de usar `KNeighborsClassifier`.

from collections import Counter

def distancia_euclidiana(punto1, punto2):
    return np.sqrt(np.sum((punto1 - punto2)**2))

class KNN_Basico:
    def __init__(self, k=3):
        self.k = k

    def fit(self, X, y):
        self.X_train = X
        self.y_train = y

    def predict(self, X):
        predicciones = [self._predecir_uno(x) for x in X]
        return np.array(predicciones)

    def _predecir_uno(self, x):
        # 1. Calcular distancias
        distancias = [distancia_euclidiana(x, x_train) for x_train in self.X_train]
        # 2. Obtener los índices de los k vecinos más cercanos
        k_indices = np.argsort(distancias)[:self.k]
        # 3. Obtener las etiquetas de esos vecinos
        k_etiquetas = [self.y_train[i] for i in k_indices]
        # 4. Voto mayoritario
        voto = Counter(k_etiquetas).most_common(1)
        return voto[0][0]

