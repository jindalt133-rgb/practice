# from multiprocessing import Process, Lock, Value


# def increment(counter,lock):
#     for i in range(1000):
#         with lock:
#             counter.value+=1

# if __name__=="__main__":
#     counter = Value('i',0)
#     lock=Lock()
#     p1= Process(target=increment, args=(counter,lock))
#     p2= Process(target= increment, args= (counter,lock))

#     p1.start(); p1.join()
#     p2.start(); p2.join()
#     print(counter.value)

'''-------------------------Rlock-------------------------------------'''

# from multiprocessing import RLock, Process


# def inner_lock(lock):
#     print("inner acquiring lock")
#     with lock:
#         print("inner releases lock")

# def outer_lock(lock):
#     print("outer acquiring lock")
#     with lock:
#         print("outer releases lock")
#         inner_lock(lock)
    
# if __name__=="__main__":
#     lock= RLock()
#     p= Process(target= outer_lock, args=(lock,))
#     p.start()
#     p.join()
"""--------------------semaphore------------------------------"""


from multiprocessing import Process, Semaphore, Value, Lock, Event
import time

def worker(sem, counter, lock, event, i):
    event.wait()

    with sem:
        time.sleep(1)

        with lock:
            counter.value += 1

        print(f"Worker {i} done")

if __name__ == "__main__":
    sem = Semaphore(3)
    counter = Value('i', 0)
    lock = Lock()
    event = Event()

    processes = [
        Process(target=worker, args=(sem, counter, lock, event, i))
        for i in range(6)
    ]

    for p in processes: p.start()

    print("Starting all workers...")
    event.set()

    for p in processes: p.join()

    print("Total completed:", counter.value)