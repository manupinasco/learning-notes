# Práctica: Paradigmas de Programación

from typing import Callable

# Definimos una función que toma otra función como argumento y la aplica a un valor
def aplicar_funcion(func: Callable[[int], int], valor: int) -> int:
    return func(valor)

# Definimos una función que vamos a usar como argumento
def cuadrado(x: int) -> int:
    return x * x

# Podemos asignar la función 'cuadrado' a una variable
mi_funcion: Callable[[int], int] = cuadrado

# Ahora podemos pasar la función 'cuadrado' (o 'mi_funcion') como argumento a 'aplicar_funcion'
resultado1: int = aplicar_funcion(cuadrado, 5)
resultado2: int = aplicar_funcion(mi_funcion, 5)
print(resultado1)  # Salida: 25
print(resultado2)  # Salida: 25

from functools import partial
def producto(x: int, y: int) -> int:
      return x * y
producto_10 = partial(producto, 10)

from pymonad.tools import curry
@curry(2)  # Aplica el decorador `curry` a la función `producto`, especificando que `producto` tomará 2 argumentos
def producto(x: int, y: int) -> int:
    return x * y
producto_10 = producto(10)

from collections.abc import Callable 
from functools import wraps  # Para mantener los metadatos originales de la función decorada.
def trim(f: Callable[[str], str]) -> Callable[[str], str]:
    # Define un decorador que recibe una función 'f' que toma una cadena y devuelve una cadena
    @wraps(f)  #asegurar que el decorador preserve ciertos atributos de la función original, como su nombre, docstring, y anotaciones, cuando ésta es envuelta por otro decorador.
    def wrapper(texto: str) -> str:
        return f(texto).strip() #eliminar los espacios en blanco (o caracteres específicos) al inicio y al final de una cadena.
    return wrapper
@trim  # Aplica el decorador 'trim' a la función 'transforma_texto'.
def transforma_texto(texto: str) -> str:
    return texto.replace('.', ' ')  
transforma_texto('  esto es una prueba. ')  # 'esto es una prueba'
# Como 'transforma_texto' está decorada con 'trim', primero se reemplazan los puntos por espacios, y luego se eliminan los espacios en blanco al principio y al final del resultado.

from typing import Callable, Any

def wrapper(f: Callable[..., Any], *args: Any, **kwargs: Any) -> Any:
    """
    Esta función toma otra función `f` y sus posibles argumentos `*args` y `**kwargs`.
    Ejecuta `f` y luego imprime el mensaje "Ejecutada f()".
    """
    # Ejecuta la función f con los argumentos proporcionados
    resultado = f(*args, **kwargs)
   
    # Imprime el mensaje de ejecución
    print(f"Ejecutada {f.__name__}()")
   
    # Devuelve el resultado de la ejecución de la función f
    return resultado



def es_primo(num:int)->bool:
    if num < 2: # Si el número es menor que 2, no es primo.
        return False
    for i in range(2, int(num**0.5) + 1): # Chequeamos divisibilidad desde 2 hasta la raíz cuadrada de num.
        if num % i == 0:
            return False
    return True # Si no encontramos ningún divisor, num es primo.
def generador_primos():
    num = 2  # Empezamos con el primer número primo.
    while True:
            if es_primo(num):
                yield num  # Si es primo, lo devolvemos usando yield.
            num += 1
primo_gen = generador_primos() # Creamos una instancia del generador de primos.
for _ in range(10): # Usamos un bucle para obtener y imprimir los primeros 10 números primos.
    print(next(primo_gen))  # Llamamos a next() para obtener el siguiente primo del generador.


from typing import Callable, Optional, TypeVar
T = TypeVar('T')
def acepta_no_valor(f: Callable[[T], T]) -> Callable[[Optional[T]], Optional[T]]:  
    # Definimos la función interna "wrapper", que envolverá la función original Esta función acepta un argumento que puede ser de tipo "T" o "None"
    def wrapper(arg: Optional[T]) -> Optional[T]:
        if arg is None: # Si el argumento recibido es "None", la función devuelve "None" sin llamar a "f"
            return None
            # Si el argumento no es "None", se ejecuta la función "f" normalmente
        return f(arg)
    return wrapper

# Decoramos la función "cuadrado" con "@acepta_no_valor" Esto significa que antes de ejecutar "cuadrado", pasará por la lógica de "acepta_no_valor"
@acepta_no_valor
def cuadrado(x: int) -> int:
  return x * x
print(cuadrado(None))# Debido al decorador, la función devolverá None en lugar de intentar calcular None * None (lo que daría error)

def decorador(func):

    def nueva_funcion(*args,**kwargs):

        res=func(*args,**kwargs)

        print(res)

        return res
    return nueva_funcion
@decorador
def funcion(num):
    return num+1

r=funcion(2)
print(r)

"""
Implemente la clase Lamparita, que sirva para representar el estado de encendido de una lamparita (encendido o apagado). 
Defina, asimismo, dos métodos que permitan encender y apagar la luz de la lamparita y otro que indique en qué estado se encuentra. 
La lamparita inicialmente está apagada.
"""

class Lamparita:

    def __init__(self):
        self.estado=0

    def encender(self):
        self.estado=1

    def apagar(self):
        self.estado=0

    def mostrar_estado(self):
        print(f"La lamparita está {'apagada' if self.estado==0 else 'prendida'}")

"""
Implemente una clase Monedero que permita gestionar la cantidad de dinero que una persona dispone en un momento dado. 
La clase deberá tener un constructor que permitirá crear un monedero con una cantidad de dinero inicial 
y deberá definir un método para meter dinero en el monedero, otro para sacarlo y finalmente, 
otro para consultar el disponible; solo podrá conocerse la cantidad de dinero del monedero a través de 
este último método. Por supuesto, no se podrá sacar más dinero del que haya en un momento dado en el monedero.
"""

class Monedero:

    def __init__(self,dinero):
        self.dinero=dinero

    def sacar(self,dinero):
        sobrante=self.dinero-dinero

        if sobrante<0:
            print("No alcanza la plata")
            return 0
        else:
            self.dinero=sobrante
            return dinero

    def meter(self,dinero):
        self.dinero+=dinero

    def cuanto_tengo(self):
        print(f"Tengo {self.dinero}$")

"""
Una cadena de restaurantes llamada "Delicioso Sabor" desea implementar 
un sistema de gestión de pedidos automatizado para mejorar la eficiencia en el manejo de sus ventas 
y optimizar el control de su inventario.
Requerimientos del Sistema:
Clase Producto:
Cada producto en el menú del restaurante debe ser representado por la clase Producto.
Los productos deben tener un nombre, precio unitario y cantidad inicial en stock.
Se debe poder actualizar la cantidad en stock de cada producto conforme se realicen pedidos.
Clase Pedido:
La clase Pedido debe registrar los detalles de cada pedido realizado por los clientes.
Cada pedido debe contener un número único de identificación, una lista de productos solicitados y su estado actual.
Se debe calcular el costo total del pedido, aplicando un descuento global del 10% por defecto.
Se debe poder actualizar el estado de los pedidos a medida que progresan en su preparación y entrega.
La cadena de restaurantes "Delicias del Mar" desea mejorar su sistema de gestión de sus sucursales i
Requerimientos Funcionales:
Clase Restaurante:
Definir una clase llamada Restaurante que contenga como atributos: nombre del restaurante, ciudad donde se encuentra y número de empleados.
Implementar un métodoobtener_numero_sucursales() que retorne el número total de sucursales de la cadena.
Implementar un método calcular_costo_operativo(empleado_promedio) que calcule el costo mensual de operación de una sucursal. Considerar un salario promedio mensual por empleado de $2000.
Crear instancias de la clase Restaurante para representar diferentes sucursales con sus respectivos nombres, ciudades y número de empleados.
Usar el método obtener_numero_sucursales() para obtener y mostrar el número total de sucursales de la cadena.
Usar el método calcular_costo_operativo() para calcular y mostrar el costo mensual de operación de cada sucursal creada.
"""

class Producto:
    def __init__(self, nombre, precio, stock_inicial):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock_inicial
   
    def actualizar_stock(self, cantidad):
        self.stock -= cantidad
   
    def __str__(self):
        return f"{self.nombre} - Precio: ${self.precio} - Stock: {self.stock}"


class Pedido:
    descuento_global = 0.1  # Descuento global del 10%

    def __init__(self, numero_pedido, productos):
        self.numero_pedido = numero_pedido
        self.productos = productos
        self.estado = "pendiente"
   
    def calcular_total(self):
        total = sum(producto.precio for producto in self.productos)
        if Pedido.descuento_global:
            total *= (1 - Pedido.descuento_global)
        return total
   
    def actualizar_estado(self, nuevo_estado):
        self.estado = nuevo_estado
   
    def __str__(self):
        return f"Número de Pedido: {self.numero_pedido}\nProductos: {', '.join(producto.nombre for producto in self.productos)}\nEstado: {self.estado}\nTotal: ${self.calcular_total():.2f}"

        
if __name__ == "__main__":
    # Creación de productos
    producto1 = Producto("Hamburguesa", 10.0, 20)
    producto2 = Producto("Pizza", 15.0, 15)
   
    # Creación de un pedido
    pedido1 = Pedido(1, [producto1, producto2])
    print("Pedido inicial:")
    print(pedido1)

    # Actualización de estado y stock
    producto1.actualizar_stock(5)
    pedido1.actualizar_estado("en preparación")
    print("\nPedido después de actualizaciones:")
    print(pedido1)

    # Agregar descuento global
    Pedido.descuento_global = 0.15  # Nuevo descuento global del 15%
    print("\nPedido con nuevo descuento:")
    print(pedido1)

class Restaurante:
    total_sucursales = 0
    salario_promedio_empleado = 2000  # Salario promedio mensual por empleado

    def __init__(self, nombre, ciudad, num_empleados):
        self.nombre = nombre
        self.ciudad = ciudad
        self.num_empleados = num_empleados
        Restaurante.total_sucursales += 1

    @classmethod
    def obtener_numero_sucursales(cls):
        return cls.total_sucursales

    @staticmethod
    def calcular_costo_operativo(empleado_promedio):
        return empleado_promedio * Restaurante.salario_promedio_empleado



# Creación de instancias de restaurantes
restaurante1 = Restaurante("Delicias del Mar - Centro", "Ciudad de México", 15)
restaurante2 = Restaurante("Delicias del Mar - Norte", "Monterrey", 12)

# Obtener y mostrar el número total de sucursales
print(f"Número total de sucursales: {Restaurante.obtener_numero_sucursales()}")  # Resultado esperado: 2 (dos sucursales creadas)

# Calcular y mostrar el costo mensual de operación de cada sucursal
costo_operativo1 = Restaurante.calcular_costo_operativo(restaurante1.num_empleados)
costo_operativo2 = Restaurante.calcular_costo_operativo(restaurante2.num_empleados)

print(f"Costo mensual de operación del restaurante {restaurante1.nombre}: ${costo_operativo1}")
# Resultado esperado para restaurante1: $30000 (15 empleados * $2000)
print(f"Costo mensual de operación del restaurante {restaurante2.nombre}: ${costo_operativo2}")
# Resultado esperado para restaurante2: $24000 (12 empleados * $2000)



class Punto:
    def __init__(self, x=0.0, y=0.0):
        self.x = x
        self.y = y
    def asignar_valores(self, x, y):
        self.x = x
        self.y = y
    def obtener_x(self):
        return self.x
    def obtener_y(self):
        return self.y

    def sumar(self, otro_punto):
        nueva_x = self.x + otro_punto.x
        nueva_y = self.y + otro_punto.y
        return Punto(nueva_x, nueva_y)

    def __eq__(self, otro_punto):
        return isinstance(otro_punto, Punto) and self.x == otro_punto.x and self.y == otro_punto.y


"""
Implemente la clase Fecha, que permita representar una terna de día, mes y año, 
todos de tipo entero. Programar un método que determine si una fecha es mayor a otra. 
Programar la sobrecarga del método __str__ y __gt__(operador mayor).
"""

class Fecha:
    def __init__(self,dia,mes,anio):
        self.dia=dia
        self.mes=mes
        self.anio=anio

    def __str__(self):
        print(f"{self.dia:02}/{self.mes:02}/{self.anio:04}")

    def __gt__(self, other):
        if self.anio>other.anio:
            return True
        elif self.anio==other.anio:
            if self.mes>other.mes:
                    return True
            elif self.mes==other.mes:
                if self.dia>other.dia:
                        return True
        else:
                                return False


class TipoDeViaje:
    def tiempo_de_demora(self, distancia, estaciones, pasajeros):
          raise NotImplementedError("Este método debe ser sobrescrito en subclases")
class Diesel(TipoDeViaje):
    def tiempo_de_demora(self, distancia, estaciones, pasajeros):
        return (distancia * estaciones / 2) + (estaciones + pasajeros / 10)
class Electrico(TipoDeViaje):
    def tiempo_de_demora(self, distancia, estaciones, pasajeros):
        return (distancia * estaciones / 2)
class AltaVelocidad(TipoDeViaje):
    def tiempo_de_demora(self, distancia, estaciones, pasajeros):
         return (distancia / 10)

class Publicacion:
    def __init__(self, titulo, precio):
        self.titulo = titulo
        self.precio = precio
    def __str__(self):
        return f"{self.titulo} - Precio: ${self.precio:.2f}"
class Libro(Publicacion):
    def __init__(self, titulo, precio, num_paginas, año_publicacion):
        super().__init__(titulo, precio)
        self.num_paginas = num_paginas
        self.año_publicacion = año_publicacion
    def __str__(self):
        return f"Libro: {self.titulo} - {self.num_paginas} páginas, Publicado en {self.año_publicacion}. Precio: ${self.precio:.2f}"
class Disco(Publicacion):
    def __init__(self, titulo, precio, duracion_minutos):
        super().__init__(titulo, precio)
        self.duracion_minutos = duracion_minutos
    def __str__(self):
        return f"Disco: {self.titulo} - Duración: {self.duracion_minutos} minutos. Precio: ${self.precio:.2f}"

class Hora:
    def __init__(self, horas=0, minutos=0, segundos=0):
        self.horas = horas
        self.minutos = minutos
        self.segundos = segundos
    def visualizar_hora(self):
        print(f"{self.horas:02}:{self.minutos:02}:{self.segundos:02}")
    def sumar_horas(self, otra_hora):
        segundos_totales = self.segundos + otra_hora.segundos
        minutos_totales = self.minutos + otra_hora.minutos + segundos_totales // 60
        horas_totales = self.horas + otra_hora.horas + minutos_totales // 60
        # Ajustar los minutos y segundos a valores válidos
        segundos_totales = segundos_totales % 60
        minutos_totales = minutos_totales % 60
        horas_totales = horas_totales % 24  # Ajuste opcional para horas mayores a 24
        return Hora(horas_totales, minutos_totales, segundos_totales) 
