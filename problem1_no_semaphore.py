import threading
import time
import random

buffer = []
BUFFER_MAX = 100
issues = []

def producer(pid):
    for i in range(3):
        p1, p2 = f"P{pid}-{i}-A", f"P{pid}-{i}-B"
        time.sleep(random.uniform(0.01, 0.05))
       
        if len(buffer) + 2 <= BUFFER_MAX:
            buffer.append(p1)
            time.sleep(random.uniform(0, 0.02))  
            buffer.append(p2)
            print(f"[Producer {pid}] Placed ({p1}, {p2}) | Buffer: {len(buffer)}")
        else:
            print(f"[Producer {pid}] Buffer FULL — pair dropped!")

def consumer():
    packaged = 0
    while packaged < 9:
        time.sleep(random.uniform(0.03, 0.07))
        if len(buffer) >= 2:
            p1 = buffer.pop(0)
            time.sleep(random.uniform(0, 0.015))  
            p2 = buffer.pop(0)
            print(f"[Consumer] Packaged ({p1}, {p2}) | Buffer: {len(buffer)}")
            packaged += 1
        elif len(buffer) == 1:
            print(f"[Consumer] WARNING: Only 1 particle — split pair risk!")
            issues.append("split pair risk")
        else:
            print(f"[Consumer] Buffer empty — would CRASH in real system!")
            issues.append("empty buffer access")

threads = [threading.Thread(target=producer, args=(i,)) for i in range(3)]
threads.append(threading.Thread(target=consumer))
for t in threads: t.start()
for t in threads: t.join()
