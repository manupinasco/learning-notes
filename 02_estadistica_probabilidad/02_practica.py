# Práctica: Estadística y Probabilidad

from statistics import NormalDist
import math
MU=0
dist=NormalDist(mu=MU,sigma=1)
def calculate_interval():
    n=100

    obs = dist.samples(n=n)
    mu_estimate=sum(obs)/n
    z_score=abs(dist.inv_cdf(0.025))

    return [mu_estimate-(z_score*math.sqrt(1/n)),mu_estimate+(z_score*math.sqrt(1/n))]

correct_intervals=0
for i in range(0,1000):
    interval=calculate_interval()
    if MU>=interval[0] and MU<=interval[1]:
        correct_intervals+=1

print(f"{correct_intervals/1000}")

import numpy as np
dist=NormalDist(mu=MU,sigma=1)
z_score=abs(dist.inv_cdf(0.025))
def calculate_interval():
    tasa_lambda = 0.5            # Frecuencia con la que ocurre el evento
    escala_beta = 1 / tasa_lambda # Parámetro que requiere NumPy (esperanza = 2.0)
    num_observaciones = 100     # Cantidad de datos a generar

    # Generación de las observaciones
    obs = np.random.exponential(scale=escala_beta, size=num_observaciones)

    mu_estimate=sum(obs)/100


    return [mu_estimate-(z_score*mu_estimate/math.sqrt(100)),mu_estimate+(z_score*mu_estimate/math.sqrt(100))]

correct_intervals=0
for i in range(0,1000):
    interval=calculate_interval()
    if 2>=interval[0] and 2<=interval[1]:
        correct_intervals+=1

print(f"{correct_intervals/1000}")

import pandas as pd


df=pd.read_csv("cloud-seeding.txt", sep=r"\s+")
seeded=df["Seeded_Clouds"]
unseeded=df["Unseeded_Clouds"]
n=len(df)
param = seeded.mean() - unseeded.mean()

s1 = seeded.std(ddof=1)
s2 = unseeded.std(ddof=1)

se = math.sqrt(
    s1**2 + s2**2
)/n
interval = [
    param - z_score * se,
    param + z_score * se
]
print(f"Se estima que es {param}")

print(f"El error estándar del parámetro es {se}")
print(f"Intervalo de confianza de 95% es: [{param-(z_score*se/math.sqrt(n))},{param+(z_score*se/math.sqrt(n))}]")

