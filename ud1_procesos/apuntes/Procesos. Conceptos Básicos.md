# PROCESOS. CONCEPTOS BÁSICOS

## Introducción y fundamentos

**Algoritmo**:
* Conjunto ordenado y finito de operaciones que permite hallar la solución a un problema.

**Programa**:
* Instrucciones que resuelven un problema.
* Toma datos de entrada y genera datos de salida.
* Estático.
* Determinista.
* Debe ejecutarse.

**Procesos**:
* Programa en ejecución.
* Dinámico
* Variables con valores.
* Condiciones que se pueden evaluar.
* Es la ejecución del algoritmo.

**Código fuente**:
* Instrucciones escritas en un lenguaje de alto nivel.

**Código ejecutable**:
* Instrucciones compiladas y lanzadas, listas para poder ejecutarse.
* Traduce el código fuente a código ejecutable.
* **Compiladores**: transforman el código fuente a código ejecutable en una plataforma concreta.
* **Intérpretes**: traducen el código fuente que está escrito en lenguaje de alto nivel a instrucciones máquina.
**Técnicas híbridas**: compilan el lenguaje de alto nivel a uno intermedio, para ser interpretado por una máquina virtual.

## Concurrencia y distribución

**Sistema monoprocesador [Sistema_monoProcesador]**:
* Sistema con procesador único.
 * Debe atender el uso de los recursos, que podrán ser compartidos o no por más de un proceso.
* **Multiprogramación // Programación concurrente**:
  * Un solo proceso en ejecución
  * Un programa es concurrente si puede soportar dos o más acciones en progreso,
  * Alterna la utilización de la CPU y demás recursos entres los distintos procesos.
* **Beneficios**:
  * Se puede repetir la carga entre varios procesadores para mejorar la velocidad de ejecución.
  - Solución de problemas principalmente concurrentes:
	+ Sistemas de control.
    + Aplicaciones con interfaz gráfica.
    + Tecnologías web.
    + Gestores de bases de datos.
  - Mejor aprovechamiento de la CPU.
* **Problemas**
  - Mantener acceso a recursos compartidos de manera correcta y eficiente.
  - Permitir a los programadores razonar sobre un programa concurrente.
  - Modelado de la composición de tareas concurrentes.
* **Características**:
  - No se puede predecir el orden de ejecución de los distintos procesos.
  - Necesita mecanismos de comunicación entre procesos para producir resultados deterministas.
* **Estados**
  * **Nuevo**: proceso en creación.
  * **Listo**: proceso esperando su ejecución.
  * **En ejecución**: proceso que se está ejecutando por la CPU.
  * **Terminado**: proceso finalizado.
  * **Bloqueado**: proceso a la espera de una operación E/S.
  * **Suspenso:** procesos guardado en memoria secundaria para liberar recursos de la memoria principal. 

**Sistema multiprocesador**:
* Sistema con más de un procesador.
* Cada CPU tiene su propia caché y acceden a una memoria compartida.
* **Multiproceso // Programación paralela**:
  * Más de un procesador.
  * Cada procesador puede ejecutar un proceso.
  * Puede soportar dos o más acciones ejecutándose simultáneamente.


**Sistema distribuido**:
* Sistema formado por múltiples equipos de uno o más procesadores.
* Los procesos se comunican a través de la red.
## Sistema Monoprocesador [#Sistema_monoProcesador]
