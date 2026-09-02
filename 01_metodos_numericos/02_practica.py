
def f(x):
    return pow(x,2)-2

def f_d(x):
    return 2*x
import time
import math
def newton(x0=1,n=1000):

    raiz=x0
    e=[]
    for i in range(n):
        raiz_previa=raiz
        raiz=raiz-f(raiz)/f_d(raiz)
        e.append(abs(raiz-raiz_previa))
    for i in range(1, len(e)):
        # Guard against math domain errors: log(0) or base = 1
        if e[i-1] > 0 and e[i]!=e[i-1]:
            delta = math.log(e[i], e[i-1])
            print(f"Iteration {i}: delta = {delta:.4f}")

    return raiz

inicio = time.perf_counter()
print(newton())
# 2. Guardar el tiempo de finalización
fin = time.perf_counter()

# 3. Calcular la diferencia
tiempo_total = fin - inicio

print(f"El tiempo de ejecución fue de {tiempo_total:.6f} segundos.")

def secante(x0=1,n=50):
    raiz=x0
    raiz_prev=0.5
    i=0
    while i<n and raiz!=raiz_prev:
        
        raiz_nueva=raiz-f(raiz)/((f(raiz)-f(raiz_prev))/(raiz-raiz_prev))
        raiz_prev=raiz
        raiz=raiz_nueva
        i+=1

    return raiz
inicio = time.perf_counter()
print(secante())
# 2. Guardar el tiempo de finalización
fin = time.perf_counter()

# 3. Calcular la diferencia
tiempo_total = fin - inicio

print(f"El tiempo de ejecución fue de {tiempo_total:.6f} segundos.") 

import math 

def f(x):
    return math.cos(x)

def g(x):
    return math.sin(x)

def repetir_f(x,n,f=f):
    while 0<n:
        x=f(x)
        n-=1
    return x

print(repetir_f(1,20))

def repetir_f_g(x,n,f=f,g=g):
    while 0<n:
        if n%2==0:
            x=f(x)
        else:
            x=g(x)
        n-=1
    return x

print(repetir_f_g(1,20))

class Funcion:
    def __init__(self,values):
        self.values=values

    def f(self,x):
        result=0
        n=len(self.values)
        for i in range(n):
            result+=self.values[i]*(x**(n-i-1))
        return result

def sgn(x):
    if x==0:
        return 0
    elif (x>0):
        return 1
    return -1


def biseccion(a,b,f=math.cos,poly=None,epsilon=None,pasos=None,COTA=100):


    if poly is None:
        funcion=f

    else:
        funcion=Funcion(poly).f

    f_a=funcion(a)
    f_b=funcion(b)
    i=0
    if(f_a==0):
        print(f"Se encontró en {i} pasos")
        return a
    elif(f_b==0):
        print(f"Se encontró en {i} pasos")
        return b
    
    if sgn(f_a)*sgn(f_b)>0:
        return "No hay cambio de signo en el intervalo"

    
    
    while i<COTA and ( (b-a)>=epsilon if pasos is None else i<pasos):
        
        c=(a+b)/2
        f_c=funcion(c)
        if (f_c==0):
            print(f"Se encontró en {i} pasos")
            return c
        elif sgn(f_c)*sgn(funcion(a)) <0:
            b=c
        else:
            a=c
        print(f"Paso {i}: {c}")
        i+=1
    
    print(f"Se encontró en {i} pasos")
    return c


print(biseccion(1,2,poly=[1,0,1,-5],epsilon=1e-10))

print(biseccion(1,2,poly=[1,0,1,-10],pasos=4))

print(biseccion(1,2,poly=[1,1,-12],epsilon=0.1))

print(biseccion(1,3,poly=[1,0,-2],epsilon=1e-10))

