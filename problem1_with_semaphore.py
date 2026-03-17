import threading
import time
import random

buffer = []
BUFFER_MAX = 100


mutex = threading.Semaphore(1)   
empty = threading.Semaphore(50)  
full  = threading.Semaphore(0)   

def producer(pid):
    for i in range(3):
        p1, p2 = f"P{pid}-{i}-A", f"P{pid}-{i}-B"
        time.sleep(random.uniform(0.01, 0.05))

        empty.acquire()  
        mutex.acquire()   

        buffer.append(p1)
        buffer.append(p2)
        print(f"[Producer {pid}] Placed ({p1}, {p2}) | Buffer: {len(buffer)}")

        mutex.release()   
        full.release()    
def consumer():
    packaged = 0
    while packaged < 9:
        full.acquire()   

        p1 = buffer.pop(0)
        p2 = buffer.pop(0)
        print(f"[Consumer] Packaged ({p1}, {p2}) | Buffer: {len(buffer)}")
        packaged += 1

        empty.release()   
        time.sleep(random.uniform(0.03, 0.07))

threads = [threading.Thread(target=producer, args=(i,)) for i in range(3)]
threads.append(threading.Thread(target=consumer))
for t in threads: t.start()
for t in threads: t.join()
