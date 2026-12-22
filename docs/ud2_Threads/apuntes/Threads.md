# THREADS
## INDICE
1. <span></span> Introducción
2. [Fundamentos de programación multihilo en Python.](#programacion-multihilo)
    2.1 Concurrencia
    2.2 Paralelismo
    2.3 GIL (Global INterpreter Locker)
    2.4 No determinismo
3. Creación y puesta en ejecución.
   3.1 Almacenamiento local.
   3.2 Herencia de la clase thread.
4. Sincronismo.
   4.1 Lock - exclusión mutua básica.
   Rlock - lock reentrante
   4.3 Event
   4.4 Condition
   4.5 Semaphore - control de recursos contados
   4.6 Temporizadores (Timers)
   4.7 Barreras (Barriers)
5. El problema productor-consumidor.
   5.1 Solución con Mecanismos Básicos (Lock y condition)
   5.2 Solución con la clase Queue.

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
### Procesos
En un sistema moderno, los procesos hacen referencia a una instacia de un programa en ejecución dónde cada procesos tiene su propio espacio en memoria, sus recursos y descriptores del sistema. Debido a esto, se les suele llamar de tipo heavyweight (pesado).

De forma predeterminada, dos procesos no comparten el mismo espacio en memoria, por lo que para poder comunicarse, tienen que hacerlo mediante mecanismo concretos como tuberías, colas o memoria compartida controlada.

### Hilos
Al contrario que los procesos, estos son unidades más ligeros pero que pertenecen a un proceso.

Todos los hilos dentro de un mismo proceso, comparten el mismo espacio de memoria.
A pesar de contar con el mismo espacio de memoria, cada hilo cuneta con su propia **pila de ejecución** (para ejecutar variables locales y llamadas a funciones), **contador de programa** (la próxima instrucción a ejecutar) y **registro de la CPU**.

El sistema operativo ve y gestiona cada hilo. A través del **scheduler**, el S.O asigna activamente tiempo de CPU a cada hilo.
Cuando un hilo se queda sin quantum o se bloquea, el **dispatcher** se encarga de hacer el cambio de contexto (guardar el estado del hilo y cargar el siguiente). Más eficiente que entre procesos.

[Volver al inicio](#indice)

## PROGRAMACION MULTIHILO

[Volver al inicio](#indice)