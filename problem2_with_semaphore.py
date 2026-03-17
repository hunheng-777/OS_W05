import threading
import time

# ─────────────────────────────────────────
# Semaphores (initial values)
# ─────────────────────────────────────────
a = threading.Semaphore(1)  # Process 1 starts immediately
b = threading.Semaphore(0)  # Process 2 blocked until P1 finishes E
c = threading.Semaphore(0)  # Process 3 blocked until P2 finishes 2nd L

# ─────────────────────────────────────────
# Shared flag to stop after HELLO
# ─────────────────────────────────────────
done = threading.Event()

# ─────────────────────────────────────────
# Process 1 — prints H and E
# ─────────────────────────────────────────
def process1():
    while not done.is_set():
        a.acquire()              # wait(a) — blocks after first run
        if done.is_set():
            break

        print("H", end="", flush=True)
        print("E", end="", flush=True)

        b.release()              # signal(b) — wake up Process 2
        # goto Loop1 → but a=0 forever, so blocks here permanently

# ─────────────────────────────────────────
# Process 2 — prints L twice
# ─────────────────────────────────────────
def process2():
    count = 0                    # count how many L's printed
    while not done.is_set():
        b.acquire()              # wait(b) — block until signaled
        if done.is_set():
            break

        print("L", end="", flush=True)
        count += 1

        if count < 2:
            b.release()          # signal(b) — wake itself for 2nd L
        else:
            c.release()          # signal(c) — wake Process 3 after 2nd L
        # goto Loop2 → blocks on wait(b) again permanently after 2nd L

# ─────────────────────────────────────────
# Process 3 — prints O and stops
# ─────────────────────────────────────────
def process3():
    c.acquire()                  # wait(c) — block until signaled
    print("O", end="", flush=True)
    print()                      # newline after HELLO
    print("\n=== HELLO printed exactly once. All processes stop. ===")
    done.set()                   # signal all threads to stop

# ─────────────────────────────────────────
# Main — start all three processes
# ─────────────────────────────────────────
if __name__ == "__main__":
    print("Output: ", end="", flush=True)

    t1 = threading.Thread(target=process1, name="Process-1")
    t2 = threading.Thread(target=process2, name="Process-2")
    t3 = threading.Thread(target=process3, name="Process-3")

    # Start all three (order doesn't matter — semaphores control sequence)
    t3.start()
    t2.start()
    t1.start()

    # Wait for all to finish
    t1.join()
    t2.join()
    t3.join()
