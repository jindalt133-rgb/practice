import threading
import queue
import time
import random

# Thread-safe queue
q = queue.Queue()

# Producer function
def producer(name):
    for i in range(3):  # Har producer 3 items daalega
        item = f"{name}-item-{i}"
        q.put(item)
        print(f"{name} ne dala: {item}")
        time.sleep(random.uniform(0.1, 0.5))  # Random delay

# Consumer function
def consumer(name):
    for i in range(5):  # Har consumer 5 baar try karega
        item = q.get()  # Agar queue empty hai toh yeh wait karega
        print(f"{name} ne nikala: {item}")
        q.task_done()
        time.sleep(random.uniform(0.2, 0.6))  # Random delay

# 3 producers
producers = [threading.Thread(target=producer, args=(f"Producer-{i+1}",)) for i in range(3)]
# 2 consumers
consumers = [threading.Thread(target=consumer, args=(f"Consumer-{i+1}",)) for i in range(2)]

# Start all threads
for t in producers + consumers:
    t.start()

# Wait for all producers to finish
for t in producers:
    t.join()

# Wait until all items are processed
q.join()