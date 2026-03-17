import threading
import time
import random

print("=" * 60)
print("PROBLEM 2: HELLO Printing — WITHOUT Semaphores (BROKEN)")
print("=" * 60)


output = []
stop_flag = False


def process1():
    global stop_flag
 
    loop_count = 0
    while not stop_flag:
        loop_count += 1
        time.sleep(random.uniform(0, 0.05))  
        output.append("H")
        time.sleep(random.uniform(0, 0.05))  
        output.append("E")
        if loop_count >= 3:                  
            stop_flag = True
            break


def process2():
 
    loop_count = 0
    while not stop_flag:
        loop_count += 1
        time.sleep(random.uniform(0, 0.05))  # random delay = random interleaving
        output.append("L")
        if loop_count >= 3:
            break


def process3():
   
    loop_count = 0
    while not stop_flag:
        loop_count += 1
        time.sleep(random.uniform(0, 0.05))  # random delay = random interleaving
        output.append("O")
        if loop_count >= 3:
            break




for run in range(1, 6):
    output.clear()
    stop_flag = False


    t1 = threading.Thread(target=process1)
    t2 = threading.Thread(target=process2)
    t3 = threading.Thread(target=process3)

    
    if run % 3 == 0:
        t3.start(); t1.start(); t2.start()   # O first
        print(f"  Run {run} start order: P3 → P1 → P2  (O starts first)")
    elif run % 3 == 1:
        t2.start(); t3.start(); t1.start()   # L first
        print(f"  Run {run} start order: P2 → P3 → P1  (L starts first)")
    else:
        t1.start(); t3.start(); t2.start()   # H first
        print(f"  Run {run} start order: P1 → P3 → P2  (H starts first)")

    t1.join()
    t2.join()
    t3.join()

    result = "".join(output)
    is_correct = result == "HELLO"

    print(f"  Output:      {''.join(output)}")
    print(f"  Expected:    HELLO")
    print(f"  Correct:     {' YES' if is_correct else ' NO — WRONG!'}")
    print()

