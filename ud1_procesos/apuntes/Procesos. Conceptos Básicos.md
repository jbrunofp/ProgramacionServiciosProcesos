# PROCESOS. CONCEPTOS BÁSICOS

## ÍNDICE
1) <span></span>[Introducción](#introducción-y-fundamentos)
2) [Concurrencia y distribución](#concurrencia-y-distribución)
3) [Gestión de proceso](#gestión-de-procesos)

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
* **Técnicas híbridas**: compilan el lenguaje de alto nivel a uno intermedio, para ser interpretado por una máquina virtual.

[Volver al inicio](#índice)
## Concurrencia y distribución

<<<<<<< HEAD
**Sistema monoprocesador**:
=======
### **Sistema monoprocesador**:
>>>>>>> 0531fedacc19aca0cc3bfa0e3b8c8f7116077732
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

### **Sistema multiprocesador**:
* Sistema con más de un procesador.
* Cada CPU tiene su propia caché y acceden a una memoria compartida.
* **Multiproceso // Programación paralela**:
  * Más de un procesador.
  * Cada procesador puede ejecutar un proceso.
  * Puede soportar dos o más acciones ejecutándose simultáneamente.


### **Sistema distribuido**:
* Sistema formado por múltiples equipos de uno o más procesadores.
* Los procesos se comunican a través de la red.

<<<<<<< HEAD
=======
[Volver al inicio](#índice)
## **Gestión de procesos**
Lo que necesita:
* **Mecanismo de interrupciones**: esto para poder detener un proceso y salvar su estado, dando así paso a otro proceso
*  **Sistema de protección del núcleo del S.O**: se deben proteger ciertos recursos e instrucciones del CPU que permite la gestión de procesos entre otras cosas.

### Dispatcher
* Asigna la CPU a un proceso que esté en listo.
* Colabora con el [**==scheduler==**](#scheduler) para seleccionar que proceso debe ser ejecutado.
* Se encarga del cambio de contexto también, es decir guarda la información del procso que debe abandonar en el [**==PCB==**](#bloque-de-control-de-proceso) (Bloque de Control de Procesos) y recupera la información que necesita el proceso nuevo que va ejecutarse.

### Bloque de Control de Proceso
Cada proceso en el sistema, se representa mediante el PCB.
Entre la información que este contiene y guarda, nos encontramos con los siguientes elementos:
* **Puntero**: apunta a otro PCB de la lista de procesos según el algoritmo de planificación.
* **Identificador del proceso**: Como su nombre inidica, se trata simplemente de un identificador, único para cada proceso.
* **Estado del proceso**: Los diferentes estados que pueda tener un procesos, aunque se guarda el estado actual de ese procesos concreto
* **Contador del programa**.
* **Registros de la CPU**: 
* **Puntero**
### Scheduler
>>>>>>> 0531fedacc19aca0cc3bfa0e3b8c8f7116077732
