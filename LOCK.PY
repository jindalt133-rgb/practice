# # import threading

# # lock = threading.Lock()
# # counter = 0

# # def increment():
# #     global counter
# #     for _ in range(1000):
# #         with lock:
# #             counter += 1

# # threads = [threading.Thread(target=increment) for _ in range(10)]
# # for t in threads:
# #     t.start()
# # for t in threads:
# #     t.join()

# # print(counter)




# import threading

# rlock = threading.RLock()
# counter = 0

# def increment():
#     global counter
#     for _ in range(1000):
#         with rlock:
#             counter+=1
#             # Yahan pe hum fir se lock acquire kar sakte hain\
#             nested_increment()

# def nested_increment():
#     global counter
#     with rlock:
#         counter += 1

# threads = [threading.Thread(target=increment) for _ in range(10)]
# for t in threads:
#     t.start()
# for t in threads:
#     t.join()

# print(counter)

import threading
import time

# Semaphore with 3 permits (sirf 3 threads ek saath kaam kar sakte hain)
semaphore = threading.Semaphore(3)

def worker(thread_id):
    print(f"Thread {thread_id} waiting for semaphore...")
    with semaphore:
        print(f"Thread {thread_id} acquired semaphore!")
        time.sleep(2)  # Simulate some work
        print(f"Thread {thread_id} releasing semaphore.")

threads = []
for i in range(6):
    t = threading.Thread(target=worker, args=(i,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()