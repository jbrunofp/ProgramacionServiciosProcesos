# THREADS
***
## INDICE
1. <span></span> [Introducción](#introduccion)
2. [Fundamentos de programación multihilo en Python.](#programacion-multihilo)
    2.1 [Concurrencia](#concurrencia)
    2.2 [Paralelismo](#paralelismo)
    2.3 [GIL (Global INterpreter Locker)](#gil)
    2.4 [No determinismo](#no-determinismo)
3. [Creación y puesta en ejecución](#creacion-y-puesta-en-ejecucion)
   3.1 [Almacenamiento local](#almacenamiento-local)
   3.2 [Herencia de la clase thread](#herencia-de-la-clase-thread)
4. [Sincronismo](#sincronismo)
   4.1 [Lock - exclusión mutua básica](#lock-exclusión-mutua-básica)
   4.2 [Rlock - lock reentrante](#rlock---lock-reentrante)
   4.3 [Event](#event)
   4.4 [Condition](#condition)
   4.5 [Semaphore - control de recursos contados](#semaphore---control-de-recursos-contados)
   4.6 [Temporizadores (Timers)](#temporizadores-timers)
   4.7 [Barreras (Barriers)](#barreras-barriers)
5. [El problema productor-consumidor](#)
   5.1 [Solución con Mecanismos Básicos (Lock y condition)](#)
   5.2 [Solución con la clase Queue](#)

### ANEXO : La cena de los filósofos
- Simulación en python con interbloqueo.
  - Representación de la cena
  - Modelo del problema
- Solución con interbloqueo con asimetría.
  - Estrategia asimétrica
  - Implementación con simetría
- El concepto Chandy/Misra
  1. Propiedad y transferencia.
  2. Estados de Tenedor (Dirty/Clean)
  3. Regla de la Cesión
  4. Solución al interbloqueo.
- Implementación conceptual en python.
  - Representación de la cena
- Implementación final.

## INTRODUCCION
***
### Procesos
En un sistema moderno, los procesos hacen referencia a una instacia de un programa en ejecución dónde cada procesos tiene su propio espacio en memoria, sus recursos y descriptores del sistema. Debido a esto, se les suele llamar de tipo heavyweight (pesado).

De forma predeterminada, dos procesos no comparten el mismo espacio en memoria, por lo que para poder comunicarse, tienen que hacerlo mediante mecanismo concretos como tuberías, colas o memoria compartida controlada.

[Volver al inicio](#indice)

### Hilos
Al contrario que los procesos, estos son unidades más ligeros pero que pertenecen a un proceso.

Todos los hilos dentro de un mismo proceso, comparten el mismo espacio de memoria.
A pesar de contar con el mismo espacio de memoria, cada hilo cuneta con su propia **pila de ejecución** (para ejecutar variables locales y llamadas a funciones), **contador de programa** (la próxima instrucción a ejecutar) y **registro de la CPU**.

El sistema operativo ve y gestiona cada hilo. A través del **scheduler**, el S.O asigna activamente tiempo de CPU a cada hilo.
Cuando un hilo se queda sin quantum o se bloquea, el **dispatcher** se encarga de hacer el cambio de contexto (guardar el estado del hilo y cargar el siguiente).
Más eficiente que entre procesos.

El programador deberá diseñar la **concurrencia** y asegurar la integridad de los datos en la memoria compartida.

Debido a que múltiples hilos pueden operar al mismo tiempo y afectar sobre las mismas variables, se deberán identificar todas las regiones críticas e implementar mecanismos de sincronización mediante el módulo **Threading** para prevenir **condiciones de carrera** e **interbloqueos**.

El programador deberá coordinar la actividad de los hilos, haciendo que se ejecuten todos  ademas de que cooperen correctamente para un resultado óptimo

[Volver al inicio](#indice)

## PROGRAMACION MULTIHILO
***
### INDICE
1. <span></span> [Concurrencia](#)
2. [Paralelismo](#)
3. [El GIL](#)
4. [No determinismo](#)

[Volver al inicio](#indice)

### Concurrencia
La concurrencia significa que varias tareas avancen progreswivamente en el tiempo, aunque no tiene porque ser de manera simultánea. Un ejemplo de esto, sería un camarero atendiendo a varios clientes en un restaurante.

La concurrencia ocurre de manera predeterminada en los hilos gracias al **sheduler**.

[Volver al inicio de sección](#indice-1)

### Paralelismo
Se trata de una concurrencia donde las tareas sí se ejecutan simultáneamente repartidas en distintos núcleos.

Sería como en el ejemplo de concurrencia pero esta vez tendríamos varios camareros.
En python, se puede tener paralelismo real debido a que cada proceso usa su intérprete sin limitaciones.

[Volver al inicio de sección](#indice-1)

### GIL
Es un mecanismo que garantiza que solo un hilo ejecute bytecode al mismo tiempo dentro de un proceso, es decir, que se ejecute código python.
No impide la concurrencia pero sí limita el paralelismo en tareas intensivas de CPU.


Hay que distinguir entre:
* **Hilos CPU-bound no pueden aprovechar múltiples núcleos**
Si una tarea requiere mucho procesamiento, da igual los hilos que tengas, todos compiten por el GIL.
* **Tareas I/O sí mejoran con hilos**
Si un hilo se mantiene demasiado tiempo en espera, este abandona la CPU y deja que otros hilos tomen el control.
* **Multiprocessing soluciona el problema**
Al usar procesos, cada tarea tiene su propio intérprete de Python, impidiendo que las tareas se bloquee entre ellas.
* **Asyncio juega otra estrategia**
Asyncio permite gestionar tareas sin implementar hilos. Las tareas se organizan y ceden el uso del intérprete de manera voluntaria, sin hacer cambio de contexto al no depender del dispatcher, mejorando así la velocidad.

Si se hace un mal diseño, se puede llegar a monopolizar la CPU.

[Volver al inicio de sección](#indice-1)

### No determinismo
Esto hace referencia a que el programador deja de controlar el orden en que cada hilo/proceso tiene acceso a la CPU ya que es el S.O quién se encarga de dar acceso y durante cuánto tiempo a cada uno en base al algoritmo de planificación y de factpres dinámicos del sistema.

[Volver al inicio de sección](#indice-1)

## CREACION Y PUESTA EN EJECUCION
***
### INDICE
1. <span></span> [Almacenamiento local]
2. [Herencia de la clase THREAD]

[Volver al inicio](#indice)

Para crear hilos en Python se utiliza la clase threading.Thread.
**Parámetros del constructor**:
* **target**: función que ejecuta el hilo.
* **args**: tupla con argumentos posicionales para **target**.
* **kwargs**: diccionario de argumentos con nombre.
* **name**: nombre identificativo del hilo.
* **daemon**: booleano que indica si el hilo debe terminar automáticamente al terminar el proceso.

```
  import threading
  import time

  def procesar_datos(origen, destino, delay=1):
      """Función que simula un procesamiento de datos."""
      print(f"[Hilo] Procesando datos desde {origen} hacia {destino}...")
      time.sleep(delay)
      print("[Hilo] Procesamiento terminado.") 
      
    if __name__ == "__main__":
    
    # args debe ser siempre una tupla (aunque sea de un solo elemento)
    argumentos_posicionales = ("servidor_A", "servidor_B")
      
      # kwargs se pasa como diccionario
      argumentos_con_nombre = {"delay": 2}

      hilo = threading.Thread(
          target=procesar_datos,
          args=argumentos_posicionales,
          kwargs=argumentos_con_nombre,
          name="HiloProcesamiento"
      )

      print("[Principal] Lanzando hilo...")
      hilo.start()

      print("[Principal] Esperando a que termine...")
      hilo.join()

      print("[Principal] Hilo finalizado.")
```

Al igual que con el modulo Process, lanzaremos el hilo con **.start** y **.join**
Mientras un hilo se bloquea, otro se puede seguir ejecutando ya que agarra el GIL.

[Volver al inicio de sección](#indice-2)

### Almacenamiento local
Cuando varios hilos comparten memoria, necesitaremos a veces que cada uno tenga su propia copia independiente de ciertas variables.
Una variable en apariencia global pero de la cual cada hilo tiene su copia.

La solución a esto es usar **threading.local()**. Se trata de un objeto que funciona como un almacén de las variables con los datos locales de cada hilo.

* creamos un objeto local_data = **threading.local()**
* le asignamos atributos como si fuera un objeto
* cada hilo accede a sus propios valores

```
import threading
import time
import random

# Objeto que almacenará datos específicos de cada hilo
datos_locales = threading.local()

def trabajador(id_hilo):
    # Cada hilo tendrá su "nombre" independiente aunque se use el mismo objeto
    datos_locales.nombre = f"Hilo-{id_hilo}"
    datos_locales.contador = 0

    for _ in range(5):
        time.sleep(random.uniform(0.1, 0.3))
        datos_locales.contador += 1
        print(f"[{datos_locales.nombre}] contador = {datos_locales.contador}")

if __name__ == "__main__":
    hilos = [threading.Thread(target=trabajador, args=(i,)) for i in range(3)]

    for h in hilos:
        h.start()

    for h in hilos:
        h.join()

    print("Finalizado.")
```

[Volver al inicio de sección](#indice-2)

### Herencia de la clase THREAD
La alternativa a usar **target=** es crear una clase que herede de **Thread** y sobreescriba el método **run()**. Sirve para mantener estado, atributos o mètodos auxiliares, además de mejorar la legibilidad del código.
```
import threading
import time

class TareaContador(threading.Thread):
    def __init__(self, nombre, limite, delay=1):
        super().__init__(name=nombre)
        self.limite = limite
        self.delay = delay

    def run(self):
        for i in range(1, self.limite + 1):
            print(f"Name: [{self.name}], Ident: [{self.ident}]  Valor: {i}")
            time.sleep(self.delay)

if __name__ == "__main__":
    hilo = TareaContador("ContadorHilo", limite=5, delay=0.5)

    print("[Principal] Iniciando hilo contador...")
    hilo.start()

    hilo.join()
    print("[Principal] El hilo contador ha terminado.")
```
[Volver al inicio de sección](#indice-2)

## SINCRONISMO
***
### INDICE
1. <span></span>[Lock - exclusión mutua básica](#lock-exclusión-mutua-básica-1)
2. [Rlock - lock reentrante](#rlock---lock-reentrante)
3. [Event](#event)
4. [Condition](#condition)
5. [Semaphore - control de recursos contados](#semaphore---control-de-recursos-contados)
6. [Temporizadores (Timers)](#temporizadores-timers)
7. [Barreras (Barriers)](#barreras-barriers)

Cuando varios hilos acceden a los recursos compartidos sin ningún tipo de control, aparecen las condiciones de carrera, resultados no deterministas y corrupción de estado.

Threading ofrece soluciones de sincronización para coordinar el acceso y garantizar consistencia.

[Volver al inicio](#indice)

### Lock-exclusión mutua básica
Los **Lock** garantizan que solo un hilo entre en la región crítica a la vez.

Dos **formas de usarlo**:
* **acquire() / release()**: útil cuando el control no cabe en un bloque compacto.
* **with lock**: más seguro pq libera el lock aunque haya excepciones. Reduce el riesgo de errores al cerrarse el candado automáticamente.

**ejemplo con acquire()**:
```
import threading
import time

contador = 0
lock = threading.Lock()

def incrementar(n):
    global contador
    for _ in range(n):
        lock.acquire()
        try:
            temp = contador
            temp += 1
            time.sleep(0.001)
            contador = temp
        finally:
            lock.release()

if __name__ == "__main__":
    hilos = [threading.Thread(target=incrementar, args=(100,)) for _ in range(5)]
    for h in hilos: h.start()
    for h in hilos: h.join()
    print("Valor final (acquire/release):", contador)
```

**ejemplo con with lock**:
```
import threading
import time

contador = 0
lock = threading.Lock()

def incrementar(n):
    global contador
    for _ in range(n):
        with lock:  # adquiere y libera automáticamente
            temp = contador
            temp += 1
            time.sleep(0.001)
            contador = temp

if __name__ == "__main__":
    hilos = [threading.Thread(target=incrementar, args=(100,)) for _ in range(5)]
    for h in hilos: h.start()
    for h in hilos: h.join()
    print("Valor final (with):", contador)
```
[Volver al inicio de sección](#indice-3)

### Rlock - lock reentrante


[Volver al inicio de sección](#indice-3)

### Event


[Volver al inicio de sección](#indice-3)

### Condition


[Volver al inicio de sección](#indice-3)

### Semaphore - control de recursos contados


[Volver al inicio de sección](#indice-3)

### Temporizadores (Timers)


[Volver al inicio de sección](#indice-3)

### Barreras (Barriers)


[Volver al inicio de sección](#indice-3)
