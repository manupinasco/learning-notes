# Teoría: Paradigmas de Programación

```text
Paradigma funcional (PF): 
- Funciones como ciudadanos de primera clase: son tratadas como objetos de cualquier otra clase.
- Composición (aplicación sucesiva de funciones).
- Inmutabilidad.
- Currificación: en vez de función con n argumentos, n funciones con un único argumento. Ej: sumar(a,b)-->sumar(a)(b) donde sumar(a) tiene dentro otra sumar_n(b).
- Función pura:
    - Transparencia referencial. Mismo input = mismo output.
    - No produce efectos secundarios. Idempotencia:
        - No se modifican variables globales. Se retorna modificada.
        - No se modifican los argumentos. Se hace una copia.
        - No hay I/O.
        - Retorna mensajes, no los printea.
        - Genera números aleatorios SÓLO si se pasa una seed como input.
- Sin bucles:
    - map(fn,it,*it)
    - filter(fn,it)
    - reduce(fn,it)

Evaluaciones:        
- Evaluación perezosa: yield es un ej. Se evalúa algo sólo cuando es necesario.
- Evaluación estricta / orden aplicativo: se evalúa de interno a externo.
- Evaluación no estricta / orden normal: se evalúa al revés, reduciendo lo externo. Se evitan las funciones más costosas.
- Evaluación de cortocircuito: con booleanas.

Aplicación:
- __slots__={'arg1',...} permite que el set de atributos sea fijo.
-     def __setattr__(self, name, value):
        raise AttributeError(f"No se puede asignar el atributo '{name}' en una instancia de Inmutable")
    def __delattr__(self, name):
        raise AttributeError(f"No se puede eliminar el atributo '{name}' en una instancia de Inmutable")
    y al llamarlo nosotros hacemos super().__setattr__

# metódos estáticos: helpers
# métodos de instancia (para mostrar un valor, por ej)
# métodos de clase (afectan atributos de la clase)
# __init__
# __str__ (legible)
# __repr__ (dev)
# __len__
# __getitem__
# __setitem__
# __eq__
# __hash__ (id del objeto)
# __iter__
# __next__
# __call__ (las instancias de una clase son funciones)
# si empieza por _ no es público
# sobreescritura --> polimorfismo (la clase abstracta padre puede tener pass en ese método)
# usar funciones internas
```
