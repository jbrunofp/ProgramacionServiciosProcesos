import threading
import time
import random
import queue

BUFFER_SIZE = 50
cola_segura = queue.Queue(maxsize=BUFFER_SIZE) 

SENTINELA = None

def productor_queue():
    for i in range(1, 51):
        time.sleep(random.uniform(0.1, 0.5)) 
        elemento = f"Tarea_{i}"
        
        cola_segura.put(elemento)
        print(f"[Productor Q]  Producido: {elemento}. Tamaño actual: {cola_segura.qsize()}")
        
    cola_segura.put(SENTINELA) 

def consumidor_queue(id_cons):
    while True:
        elemento = cola_segura.get()
        
        if elemento is SENTINELA:
            cola_segura.put(SENTINELA) 
            break
            
        print(f"[Consumidor Q_{id_cons}] Procesando: {elemento}")
        time.sleep(random.uniform(0.5, 1.5))
        
        cola_segura.task_done() 

if __name__ == "__main__":
    h_prod = threading.Thread(target=productor_queue, name="Prod")
    
    h_prod.start()

    trabajadores = [] 

    for i in range(1, 4):
        t = threading.Thread(target=consumidor_queue, args=(i,))
        t.start()
        trabajadores.append(t)

    for t in trabajadores:
        t.join()